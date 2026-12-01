import os

import matplotlib.pyplot as plt
import pandas as pd
import statsmodels.formula.api as smf

# Plot pre-policy overdose death trends for FL, WA, and candidate control states for each.
# Hidden (suppressed) counts are between 1 and 9 deaths, so each chart is drawn
# twice: once counting hidden counts as 1 (low) and once as 9 (high).
# The true death rate lies between the two versions.

mortality = pd.read_parquet("mortality_county_year.parquet")


# Two-letter state code, taken from the end of the county name ("Liberty County, FL")
mortality["state"] = mortality["County"].str[-2:]


# Low and high versions of the death counts
mortality["deaths_low"] = mortality["overdose_deaths"]
mortality.loc[mortality["count_suppressed"], "deaths_low"] = 1

mortality["deaths_high"] = mortality["overdose_deaths"]
mortality.loc[mortality["count_suppressed"], "deaths_high"] = 9

# Every row should now have a number
assert mortality["deaths_low"].notna().all()
assert mortality["deaths_high"].notna().all()


# State-level overdose deaths per 100,000 residents for each year
state_year = mortality.groupby(["state", "year"], as_index=False)[
    ["deaths_low", "deaths_high", "population"]
].sum()
state_year["rate_low"] = state_year["deaths_low"] / state_year["population"] * 100000
state_year["rate_high"] = state_year["deaths_high"] / state_year["population"] * 100000


# Candidates from control_state_pretrends.py (PR #4), plus the states that
# match on both shipments and deaths in the all-states ranking below:
# NV and IN for FL, IL for WA
cases = {
    "FL": (2009, ["PA", "MD", "RI", "MA", "NV", "IN"]),
    "WA": (2011, ["MN", "NE", "ND", "IL", "OR"]),
}

os.makedirs("outputs", exist_ok=True)


for treated, (last_pre_year, controls) in cases.items():
    pre = state_year[
        state_year["state"].isin([treated] + controls)
        & (state_year["year"] <= last_pre_year)
    ]

    # Print the yearly values so we can compare them
    print(f"\n{treated} and candidate controls, deaths per 100,000 (hidden = 1):")
    print(pre.pivot(index="year", columns="state", values="rate_low").round(1))
    print(f"\n{treated} and candidate controls, deaths per 100,000 (hidden = 9):")
    print(pre.pivot(index="year", columns="state", values="rate_high").round(1))

    # Left: hidden counts as 1. Right: hidden counts as 9. Same y-axis on both.
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(12, 5), sharey=True)

    for state in [treated] + controls:
        data = pre[pre["state"] == state]
        if state == treated:
            ax1.plot(
                data["year"],
                data["rate_low"],
                color="black",
                linewidth=3,
                marker="o",
                label=f"{state} (treated)",
            )
            ax2.plot(
                data["year"],
                data["rate_high"],
                color="black",
                linewidth=3,
                marker="o",
                label=f"{state} (treated)",
            )
        else:
            ax1.plot(data["year"], data["rate_low"], marker="o", label=state)
            ax2.plot(data["year"], data["rate_high"], marker="o", label=state)

    ax1.set_title("Hidden counts set to 1 (low)")
    ax2.set_title("Hidden counts set to 9 (high)")
    for ax in [ax1, ax2]:
        ax.set_xlabel("Year")
        ax.set_xticks(range(2006, last_pre_year + 1))
    ax1.set_ylabel("Overdose deaths per 100,000 residents")
    ax1.legend()
    fig.suptitle(f"Pre-policy overdose death rates: {treated} vs candidate controls")
    fig.tight_layout()
    fig.savefig(f"outputs/mortality_pretrends_{treated}.png", dpi=150)
    plt.close(fig)


# Check all states, not only the candidates from PR #4.
# For each state, fit a straight line through its pre-policy death rates
# and compare its slope (change per year) with the treated state's slope.
# Not controls: the treated states, TX (its own opioid rule in 2007) and DC.
not_controls = ["FL", "WA", "TX", "DC"]

for treated, (last_pre_year, controls) in cases.items():
    pre = state_year[state_year["year"] <= last_pre_year]

    rows = []
    for state in sorted(pre["state"].unique()):
        data = pre[pre["state"] == state]
        slope_low = smf.ols("rate_low ~ year", data=data).fit().params["year"]
        slope_high = smf.ols("rate_high ~ year", data=data).fit().params["year"]
        gap = (data["rate_high"] - data["rate_low"]).mean()
        rows.append(
            {
                "state": state,
                "slope_low": slope_low,
                "slope_high": slope_high,
                "avg_gap_high_minus_low": gap,
            }
        )
    slopes = pd.DataFrame(rows)

    # Differences from the treated state's slope (0 means the same speed)
    treated_row = slopes[slopes["state"] == treated]
    slopes["diff_low"] = slopes["slope_low"] - treated_row["slope_low"].iloc[0]
    slopes["diff_high"] = slopes["slope_high"] - treated_row["slope_high"].iloc[0]
    slopes["abs_diff_low"] = slopes["diff_low"].abs()

    ranking = slopes[~slopes["state"].isin(not_controls)]
    ranking = ranking.sort_values("abs_diff_low")
    ranking.to_csv(f"outputs/mortality_pretrend_ranking_{treated}.csv", index=False)

    print(f"\n{treated}: pre-policy death rate slope, per year (hidden = 1 and 9):")
    print(treated_row[["slope_low", "slope_high"]].round(2).to_string(index=False))
    print(f"\nStates closest to {treated} (smallest slope difference first):")
    print(
        ranking[["state", "diff_low", "diff_high", "avg_gap_high_minus_low"]]
        .head(10)
        .round(2)
        .to_string(index=False)
    )
