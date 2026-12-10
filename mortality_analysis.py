import os

import matplotlib.pyplot as plt
import pandas as pd
import statsmodels.formula.api as smf

# Treated state: (first post-policy year, proposed control states)
cases = {
    "FL": (2010, ["MI", "PA", "AZ"]),
    "WA": (2012, ["IL", "OR", "NC"]),
}

# Large counties: 100,000 or more residents in 2006
large_cutoff = 100000

mortality = pd.read_parquet("mortality_county_year.parquet")
mortality["state"] = mortality["County"].str[-2:]

# Keep only the treated states and their controls, with each one's policy year
rows = []
for treated, (policy_year, controls) in cases.items():
    for state in [treated] + controls:
        rows.append({"state": state, "policy_year": policy_year})
policy = pd.DataFrame(rows)

mortality = pd.merge(mortality, policy, on="state", how="inner", validate="m:1")
mortality["post"] = mortality["year"] >= mortality["policy_year"]

# County size groups, used to fill hidden counts from similar counties
mortality["size_group"] = "medium"
mortality.loc[mortality["population"] < 25000, "size_group"] = "small"
mortality.loc[mortality["population"] >= 100000, "size_group"] = "large"

# Death rate of reported counties in the same state, period and size group
reported = mortality[~mortality["count_suppressed"]]

group_rates = reported.groupby(["state", "post", "size_group"], as_index=False)[
    ["overdose_deaths", "population"]
].sum()
group_rates["group_rate"] = group_rates["overdose_deaths"] / group_rates["population"]
group_rates = group_rates[["state", "post", "size_group", "group_rate"]]

# Backup if a group has no reported counties: same state and period
state_rates = reported.groupby(["state", "post"], as_index=False)[
    ["overdose_deaths", "population"]
].sum()
state_rates["state_rate"] = state_rates["overdose_deaths"] / state_rates["population"]
state_rates = state_rates[["state", "post", "state_rate"]]

mortality = pd.merge(
    mortality,
    group_rates,
    on=["state", "post", "size_group"],
    how="left",
    validate="m:1",
)
mortality = pd.merge(
    mortality, state_rates, on=["state", "post"], how="left", validate="m:1"
)
mortality.loc[mortality["group_rate"].isna(), "group_rate"] = mortality["state_rate"]

# Fill hidden counts, kept between 1 and 9
hidden = mortality["count_suppressed"]
mortality["deaths_filled"] = mortality["overdose_deaths"]
mortality.loc[hidden, "deaths_filled"] = (
    mortality.loc[hidden, "group_rate"] * mortality.loc[hidden, "population"]
)
mortality.loc[hidden & (mortality["deaths_filled"] < 1), "deaths_filled"] = 1
mortality.loc[hidden & (mortality["deaths_filled"] > 9), "deaths_filled"] = 9

# Low and high versions, for the check
mortality["deaths_low"] = mortality["overdose_deaths"]
mortality.loc[hidden, "deaths_low"] = 1
mortality["deaths_high"] = mortality["overdose_deaths"]
mortality.loc[hidden, "deaths_high"] = 9

assert mortality["deaths_filled"].notna().all()
assert mortality["deaths_filled"].between(0, mortality["deaths_high"]).all()

print("Hidden counts per state, and their average filled value:")
print(
    mortality[hidden].groupby("state")["deaths_filled"].agg(["count", "mean"]).round(2)
)

# Each county's population in 2006, so a county stays in the same group every year
population_2006 = mortality[mortality["year"] == 2006][["County", "population"]]
population_2006 = population_2006.rename(columns={"population": "population_2006"})
mortality = pd.merge(
    mortality, population_2006, on="County", how="left", validate="m:1"
)
assert mortality["population_2006"].notna().all()
mortality["large_county"] = mortality["population_2006"] >= large_cutoff

# How much of the small counties is hidden
small = mortality[mortality["population_2006"] < 25000]
small_counties = small.groupby(["state", "County"], as_index=False)[
    "count_suppressed"
].sum()
small_counties["hidden_all_years"] = small_counties["count_suppressed"] == 10
small_summary = small.groupby("state", as_index=False)["count_suppressed"].mean()
small_summary = small_summary.rename(columns={"count_suppressed": "share_years_hidden"})
small_all_years = small_counties.groupby("state", as_index=False)[
    "hidden_all_years"
].agg(["sum", "count"])
small_all_years = small_all_years.rename(
    columns={"sum": "counties_hidden_all_years", "count": "small_counties"}
)
small_summary = pd.merge(small_summary, small_all_years, on="state", validate="1:1")
print("\nCounties under 25,000 residents in 2006:")
print(small_summary.round(2).to_string(index=False))

# What the large counties cover
counties_2006 = mortality[mortality["year"] == 2006]
large_summary = counties_2006.groupby("state", as_index=False)["population"].sum()
large_summary = large_summary.rename(columns={"population": "state_population"})
large_2006 = counties_2006[counties_2006["large_county"]]
large_counts = large_2006.groupby("state", as_index=False)["population"].agg(
    ["count", "sum"]
)
large_counts = large_counts.rename(
    columns={"count": "large_counties", "sum": "large_population"}
)
large_summary = pd.merge(
    large_summary, large_counts, on="state", how="left", validate="1:1"
)
large_summary["share_of_population"] = (
    large_summary["large_population"] / large_summary["state_population"]
)
large_hidden = (
    mortality[mortality["large_county"]]
    .groupby("state", as_index=False)["count_suppressed"]
    .mean()
)
large_hidden = large_hidden.rename(columns={"count_suppressed": "share_years_hidden"})
large_summary = pd.merge(
    large_summary, large_hidden, on="state", how="left", validate="1:1"
)
print(f"\nCounties with {large_cutoff:,} or more residents in 2006:")
print(
    large_summary[
        ["state", "large_counties", "share_of_population", "share_years_hidden"]
    ]
    .round(3)
    .to_string(index=False)
)

os.makedirs("outputs", exist_ok=True)
small_summary.to_csv("outputs/mortality_small_counties.csv", index=False)
large_summary.to_csv("outputs/mortality_large_counties.csv", index=False)


# State-level deaths per 100,000 for each year (population weighted)
def make_state_year(data):
    state_year = data.groupby(["state", "year"], as_index=False)[
        ["deaths_filled", "deaths_low", "deaths_high", "population"]
    ].sum()
    for version in ["filled", "low", "high"]:
        state_year[f"rate_{version}"] = (
            state_year[f"deaths_{version}"] / state_year["population"] * 100000
        )
    return state_year


# Straight line over the years, with a 95% confidence band
def fit_line(data, value_col):
    model = smf.ols(f"{value_col} ~ year", data=data).fit()
    years = pd.DataFrame({"year": range(data["year"].min(), data["year"].max() + 1)})
    prediction = model.get_prediction(years).summary_frame(alpha=0.05)
    years["fit"] = prediction["mean"].values
    years["lower"] = prediction["mean_ci_lower"].values
    years["upper"] = prediction["mean_ci_upper"].values
    return model, years


# Points, and the pre and post lines with their bands
def draw_group(ax, data, value_col, policy_year, color, label):
    pre = data[data["year"] < policy_year]
    post = data[data["year"] >= policy_year]
    ax.scatter(data["year"], data[value_col], color=color, alpha=0.4)
    for part, part_label in [(pre, label), (post, None)]:
        model, line = fit_line(part, value_col)
        ax.plot(line["year"], line["fit"], color=color, linewidth=2, label=part_label)
        ax.fill_between(
            line["year"], line["lower"], line["upper"], color=color, alpha=0.2
        )


# Change in level at the policy year, and change in yearly slope
def jump_and_slope_change(data, value_col, policy_year):
    pre = data[data["year"] < policy_year]
    post = data[data["year"] >= policy_year]
    pre_model = smf.ols(f"{value_col} ~ year", data=pre).fit()
    post_model = smf.ols(f"{value_col} ~ year", data=post).fit()
    pre_value = pre_model.params["Intercept"] + pre_model.params["year"] * policy_year
    post_value = (
        post_model.params["Intercept"] + post_model.params["year"] * policy_year
    )
    jump = post_value - pre_value
    slope_change = post_model.params["year"] - pre_model.params["year"]
    return jump, slope_change


def plot_prepost(state_year, value_col, ylabel, treated, policy_year, title, filename):
    data = state_year[state_year["state"] == treated]
    fig, ax = plt.subplots(figsize=(8, 5))
    draw_group(ax, data, value_col, policy_year, "black", treated)
    ax.axvline(policy_year - 0.5, color="gray", linestyle="--")
    ax.set_title(title)
    ax.set_xlabel("Year")
    ax.set_ylabel(ylabel)
    ax.legend()
    fig.tight_layout()
    fig.savefig(filename, dpi=150)
    plt.close(fig)


def plot_did(
    state_year, value_col, ylabel, treated, controls, policy_year, title, filename
):
    treated_data = state_year[state_year["state"] == treated]
    control_data = state_year[state_year["state"].isin(controls)]
    # One dot per year for the control group: average of the control states
    control_data = control_data.groupby("year", as_index=False)[value_col].mean()
    fig, ax = plt.subplots(figsize=(8, 5))
    draw_group(ax, treated_data, value_col, policy_year, "black", treated)
    draw_group(
        ax,
        control_data,
        value_col,
        policy_year,
        "tab:blue",
        "Controls (average): " + ", ".join(controls),
    )
    ax.axvline(policy_year - 0.5, color="gray", linestyle="--")
    ax.set_title(title)
    ax.set_xlabel("Year")
    ax.set_ylabel(ylabel)
    ax.legend()
    fig.tight_layout()
    fig.savefig(filename, dpi=150)
    plt.close(fig)


ylabel = "Overdose deaths per 100,000 residents"
results = []

# All counties, then large counties only
samples = [
    ("all", mortality, "", ""),
    (
        "large",
        mortality[mortality["large_county"]],
        "_large",
        " (counties of 100,000+)",
    ),
]

for sample_name, sample_data, sample_ending, title_note in samples:
    state_year = make_state_year(sample_data)
    state_year.to_csv(f"outputs/mortality_state_year{sample_ending}.csv", index=False)

    for treated, (policy_year, controls) in cases.items():
        for version in ["filled", "low", "high"]:
            value_col = f"rate_{version}"
            if version == "filled":
                ending = sample_ending
            else:
                ending = f"{sample_ending}_{version}"

            plot_prepost(
                state_year,
                value_col,
                ylabel,
                treated,
                policy_year,
                f"{treated}: before and after the policy{title_note}",
                f"outputs/mortality_prepost_{treated}{ending}.png",
            )
            plot_did(
                state_year,
                value_col,
                ylabel,
                treated,
                controls,
                policy_year,
                f"{treated} vs control states: difference-in-differences{title_note}",
                f"outputs/mortality_did_{treated}{ending}.png",
            )

            treated_data = state_year[state_year["state"] == treated]
            control_data = state_year[state_year["state"].isin(controls)]
            treated_jump, treated_slope = jump_and_slope_change(
                treated_data, value_col, policy_year
            )
            control_jump, control_slope = jump_and_slope_change(
                control_data, value_col, policy_year
            )
            results.append(
                {
                    "counties": sample_name,
                    "treated": treated,
                    "hidden_counts": version,
                    "treated_jump": treated_jump,
                    "control_jump": control_jump,
                    "did_jump": treated_jump - control_jump,
                    "treated_slope_change": treated_slope,
                    "control_slope_change": control_slope,
                    "did_slope_change": treated_slope - control_slope,
                }
            )

results = pd.DataFrame(results)
results.to_csv("outputs/mortality_did_results.csv", index=False)
print("\nDifference-in-differences, deaths per 100,000:")
print(results.round(2).to_string(index=False))
