import os

import matplotlib.pyplot as plt
import pandas as pd
import statsmodels.formula.api as smf

# Pre-post and difference-in-differences charts for opioid shipments.
# Controls are the ones proposed in PR #7, same as the mortality analysis.
# The chart functions are reused from mortality_analysis.py (PR #8).

# Treated state: (first post-policy year, control states)
cases = {
    "FL": (2010, ["MI", "PA", "AZ"]),
    "WA": (2012, ["IL", "OR", "NC"]),
}


# State-level MME per resident for each year (population weighted)
def make_state_year(filename):
    shipments = pd.read_parquet(filename)
    state_year = shipments.groupby(["BUYER_STATE", "year"], as_index=False)[
        ["total_mme", "population"]
    ].sum()
    state_year["mme_per_capita"] = state_year["total_mme"] / state_year["population"]
    state_year = state_year.rename(columns={"BUYER_STATE": "state"})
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


def plot_prepost(state_year, value_col, ylabel, treated, policy_year, filename):
    data = state_year[state_year["state"] == treated]
    fig, ax = plt.subplots(figsize=(8, 5))
    draw_group(ax, data, value_col, policy_year, "black", treated)
    ax.axvline(policy_year - 0.5, color="gray", linestyle="--")
    ax.set_title(f"{treated}: opioid shipments before and after the policy")
    ax.set_xlabel("Year")
    ax.set_ylabel(ylabel)
    ax.legend()
    fig.tight_layout()
    fig.savefig(filename, dpi=150)
    plt.close(fig)


def plot_did(state_year, value_col, ylabel, treated, controls, policy_year, filename):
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
    ax.set_title(f"{treated} vs control states: opioid shipments")
    ax.set_xlabel("Year")
    ax.set_ylabel(ylabel)
    ax.legend()
    fig.tight_layout()
    fig.savefig(filename, dpi=150)
    plt.close(fig)


os.makedirs("outputs", exist_ok=True)
ylabel = "MME per resident"

# Main data, and a check that also includes treatment centers
versions = {
    "main": "opioid_shipments_per_capita.parquet",
    "with_treatment_centers": "opioid_shipments_per_capita_with_separate.parquet",
}

results = []
for version, filename in versions.items():
    state_year = make_state_year(filename)

    for treated, (policy_year, controls) in cases.items():
        # Charts only for the main data
        if version == "main":
            plot_prepost(
                state_year,
                "mme_per_capita",
                ylabel,
                treated,
                policy_year,
                f"outputs/shipments_prepost_{treated}.png",
            )
            plot_did(
                state_year,
                "mme_per_capita",
                ylabel,
                treated,
                controls,
                policy_year,
                f"outputs/shipments_did_{treated}.png",
            )

        treated_data = state_year[state_year["state"] == treated]
        control_data = state_year[state_year["state"].isin(controls)]
        treated_jump, treated_slope = jump_and_slope_change(
            treated_data, "mme_per_capita", policy_year
        )
        control_jump, control_slope = jump_and_slope_change(
            control_data, "mme_per_capita", policy_year
        )
        results.append(
            {
                "treated": treated,
                "data": version,
                "treated_jump": treated_jump,
                "control_jump": control_jump,
                "did_jump": treated_jump - control_jump,
                "treated_slope_change": treated_slope,
                "control_slope_change": control_slope,
                "did_slope_change": treated_slope - control_slope,
            }
        )

results = pd.DataFrame(results)
results.to_csv("outputs/shipments_did_results.csv", index=False)
print("Difference-in-differences, MME per resident:")
print(results.round(1).to_string(index=False))
