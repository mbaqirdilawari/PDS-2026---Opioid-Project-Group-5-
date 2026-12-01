import os

import matplotlib.pyplot as plt
import pandas as pd
import statsmodels.formula.api as smf

# Proposing three control states each for FL and WA, used for both shipments and deaths

max_gap = 5
number_of_controls = 3

cases = {"FL": 2009, "WA": 2011}

# Never control states are both treated states, and DC (which is not a state)
always_out = ["FL", "WA", "DC"]

# These states had their own opioid or drug policy changes during the post-policy years
policy_changes = {
    "FL": [
        "AL",
        "AR",
        "CA",
        "DE",
        "GA",
        "HI",
        "KS",
        "KY",
        "LA",
        "MA",
        "MD",
        "ME",
        "MN",
        "MS",
        "MT",
        "NH",
        "NJ",
        "NM",
        "NV",
        "NY",
        "OH",
        "OR",
        "RI",
        "SD",
        "TN",
        "TX",
        "VT",
        "WI",
        "WV",
        "WY",
    ],
    "WA": [
        "AL",
        "AR",
        "CA",
        "DE",
        "GA",
        "HI",
        "KY",
        "LA",
        "MA",
        "MD",
        "ME",
        "MT",
        "NH",
        "NJ",
        "NM",
        "NY",
        "RI",
        "SD",
        "TN",
        "TX",
        "VT",
        "WI",
        "WV",
        "WY",
    ],
}


# Shipments on state-level MME per resident for each year
shipments = pd.read_parquet("opioid_shipments_per_capita.parquet")
ship_state_year = shipments.groupby(["BUYER_STATE", "year"], as_index=False)[
    ["total_mme", "population"]
].sum()
ship_state_year["mme_per_capita"] = (
    ship_state_year["total_mme"] / ship_state_year["population"]
)
ship_state_year = ship_state_year.rename(columns={"BUYER_STATE": "state"})


# Deaths: state-level deaths per 100,000, with hidden counts as 1 and as 9
mortality = pd.read_parquet("mortality_county_year.parquet")
mortality["state"] = mortality["County"].str[-2:]

mortality["deaths_low"] = mortality["overdose_deaths"]
mortality.loc[mortality["count_suppressed"], "deaths_low"] = 1
mortality["deaths_high"] = mortality["overdose_deaths"]
mortality.loc[mortality["count_suppressed"], "deaths_high"] = 9

death_state_year = mortality.groupby(["state", "year"], as_index=False)[
    ["deaths_low", "deaths_high", "population"]
].sum()
death_state_year["rate_low"] = (
    death_state_year["deaths_low"] / death_state_year["population"] * 100000
)
death_state_year["rate_high"] = (
    death_state_year["deaths_high"] / death_state_year["population"] * 100000
)


os.makedirs("outputs", exist_ok=True)

for treated, last_pre_year in cases.items():
    ship_pre = ship_state_year[ship_state_year["year"] <= last_pre_year]
    death_pre = death_state_year[death_state_year["year"] <= last_pre_year]

    # Slopes for every state in both datasets
    rows = []
    for state in sorted(ship_pre["state"].unique()):
        ship_data = ship_pre[ship_pre["state"] == state]
        death_data = death_pre[death_pre["state"] == state]
        if len(death_data) == 0:
            continue
        rows.append(
            {
                "state": state,
                "ship_slope": smf.ols("mme_per_capita ~ year", data=ship_data)
                .fit()
                .params["year"],
                "death_slope_low": smf.ols("rate_low ~ year", data=death_data)
                .fit()
                .params["year"],
                "death_slope_high": smf.ols("rate_high ~ year", data=death_data)
                .fit()
                .params["year"],
                "death_gap": (death_data["rate_high"] - death_data["rate_low"]).mean(),
            }
        )
    slopes = pd.DataFrame(rows)

    # Differences from the treated state's slopes (0 means the same speed)
    treated_row = slopes[slopes["state"] == treated]
    slopes["ship_diff"] = (
        slopes["ship_slope"] - treated_row["ship_slope"].iloc[0]
    ).abs()
    slopes["death_diff_low"] = (
        slopes["death_slope_low"] - treated_row["death_slope_low"].iloc[0]
    ).abs()
    slopes["death_diff_high"] = (
        slopes["death_slope_high"] - treated_row["death_slope_high"].iloc[0]
    ).abs()

    # Worse of the two death differences
    slopes["death_diff"] = slopes["death_diff_low"]
    high_is_bigger = slopes["death_diff_high"] > slopes["death_diff_low"]
    slopes.loc[high_is_bigger, "death_diff"] = slopes.loc[
        high_is_bigger, "death_diff_high"
    ]

    # Keep only eligible states, counting how many are left after each step
    step_names = []
    step_counts = []

    step_names.append("States in our data (Alaska excluded)")
    step_counts.append(len(slopes))

    eligible = slopes[~slopes["state"].isin(always_out)]
    step_names.append("Remove FL, WA and DC")
    step_counts.append(len(eligible))

    eligible = eligible[~eligible["state"].isin(policy_changes[treated])]
    step_names.append("Remove own policy changes")
    step_counts.append(len(eligible))

    eligible = eligible[eligible["death_gap"] <= max_gap].copy()
    step_names.append("Remove too many hidden death counts")
    step_counts.append(len(eligible))

    # Rank on each outcome (1 = closest match) and sort, then number the rows
    eligible = eligible.sort_values("ship_diff")
    eligible["ship_rank"] = range(1, len(eligible) + 1)
    eligible = eligible.sort_values("death_diff")
    eligible["death_rank"] = range(1, len(eligible) + 1)

    # Add the two ranks
    eligible["total_rank"] = eligible["ship_rank"] + eligible["death_rank"]
    eligible = eligible.sort_values(["total_rank", "death_diff"])
    eligible.to_csv(f"outputs/control_ranking_{treated}.csv", index=False)

    controls = list(eligible["state"].head(number_of_controls))
    step_names.append("Rank and keep the top 3")
    step_counts.append(len(controls))

    # Funneling how many states are left after each step
    funnel = pd.DataFrame({"step": step_names, "states_left": step_counts})
    print(f"\n{treated} funnel:")
    print(funnel.to_string(index=False))

    fig, ax = plt.subplots(figsize=(9, 4))
    ax.barh(funnel["step"], funnel["states_left"], color="steelblue")
    for i in range(len(funnel)):
        ax.text(
            funnel["states_left"][i] + 0.5,
            i,
            str(funnel["states_left"][i]),
            va="center",
        )
    ax.set_xlim(0, funnel["states_left"].max() + 5)
    ax.invert_yaxis()
    ax.set_xlabel("Number of states left")
    ax.set_title(f"Choosing control states for {treated}: {', '.join(controls)}")
    fig.tight_layout()
    fig.savefig(f"outputs/control_funnel_{treated}.png", dpi=150)
    plt.close(fig)

    print(f"\n{treated} pre-policy slopes, per year:")
    print(
        treated_row[["ship_slope", "death_slope_low", "death_slope_high", "death_gap"]]
        .round(2)
        .to_string(index=False)
    )
    print(f"\nBest matches for {treated} (smallest total rank first):")
    print(
        eligible[
            [
                "state",
                "ship_diff",
                "death_diff",
                "death_gap",
                "ship_rank",
                "death_rank",
                "total_rank",
            ]
        ]
        .head(10)
        .round(2)
        .to_string(index=False)
    )
    print(f"\nProposed controls for {treated}: {controls}")

    # Charts with treated state in black, proposed controls in color
    fig, (ax1, ax2, ax3) = plt.subplots(1, 3, figsize=(16, 5))
    for state in [treated] + controls:
        ship_data = ship_pre[ship_pre["state"] == state]
        death_data = death_pre[death_pre["state"] == state]
        if state == treated:
            color = "black"
            width = 3
            label = f"{state} (treated)"
        else:
            color = None
            width = 1.5
            label = state
        ax1.plot(
            ship_data["year"],
            ship_data["mme_per_capita"],
            marker="o",
            color=color,
            linewidth=width,
            label=label,
        )
        ax2.plot(
            death_data["year"],
            death_data["rate_low"],
            marker="o",
            color=color,
            linewidth=width,
            label=label,
        )
        ax3.plot(
            death_data["year"],
            death_data["rate_high"],
            marker="o",
            color=color,
            linewidth=width,
            label=label,
        )

    ax1.set_title("Shipments")
    ax1.set_ylabel("MME per resident")
    ax2.set_title("Deaths, hidden counts set to 1 (low)")
    ax2.set_ylabel("Overdose deaths per 100,000 residents")
    ax3.set_title("Deaths, hidden counts set to 9 (high)")
    ax3.set_ylabel("Overdose deaths per 100,000 residents")
    for ax in [ax1, ax2, ax3]:
        ax.set_xlabel("Year")
        ax.set_xticks(range(2006, last_pre_year + 1))
        ax.legend()

    fig.suptitle(f"Pre-policy trends: {treated} vs proposed control states")
    fig.tight_layout()
    fig.savefig(f"outputs/proposed_controls_{treated}.png", dpi=150)
    plt.close(fig)

    # Charts: yearly values as dots and the fitted straight line, treated state in black
    fig, (ax1, ax2, ax3) = plt.subplots(1, 3, figsize=(16, 5))
    control_colors = ["tab:blue", "tab:orange", "tab:green"]
    panels = [
        (ax1, ship_pre, "mme_per_capita", "ship_slope"),
        (ax2, death_pre, "rate_low", "death_slope_low"),
        (ax3, death_pre, "rate_high", "death_slope_high"),
    ]
    for i, state in enumerate([treated] + controls):
        if state == treated:
            color = "black"
            width = 3
            name = f"{state} (treated)"
        else:
            color = control_colors[i - 1]
            width = 2
            name = state
        for ax, data, value_col, slope_col in panels:
            state_data = data[data["state"] == state]
            slope = slopes.loc[slopes["state"] == state, slope_col].iloc[0]
            # The fitted line passes through the average year and average value
            fitted = state_data[value_col].mean() + slope * (
                state_data["year"] - state_data["year"].mean()
            )
            ax.scatter(state_data["year"], state_data[value_col], color=color, alpha=0.4)
            ax.plot(
                state_data["year"],
                fitted,
                color=color,
                linewidth=width,
                label=f"{name}: {slope:+.2f} per year",
            )

    ax1.set_title("Shipments")
    ax1.set_ylabel("MME per resident")
    ax2.set_title("Deaths, hidden counts set to 1 (low)")
    ax2.set_ylabel("Overdose deaths per 100,000 residents")
    ax3.set_title("Deaths, hidden counts set to 9 (high)")
    ax3.set_ylabel("Overdose deaths per 100,000 residents")
    for ax in [ax1, ax2, ax3]:
        ax.set_xlabel("Year")
        ax.set_xticks(range(2006, last_pre_year + 1))
        ax.legend(fontsize=8)

    fig.suptitle(f"Pre-policy trends and fitted straight lines: {treated} vs proposed control states")
    fig.tight_layout()
    fig.savefig(f"outputs/proposed_controls_{treated}_fitted.png", dpi=150)
    plt.close(fig)