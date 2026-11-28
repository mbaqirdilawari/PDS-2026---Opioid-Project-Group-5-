import os

import matplotlib.pyplot as plt
import pandas as pd

# Plot pre-policy overdose death trends for FL, WA, and candidate control states for each.
# Hidden (suppressed) counts are between 1 and 9 deaths, so each chart is drawn
# twice: once counting hidden counts as 1 (low) and once as 9 (high).
# The true death rate lies between the two versions. 

mortality = pd.read_parquet("mortality_county_year.parquet")


# Two-letter codes for the states we compare, matched by state FIPS code
states = pd.DataFrame(
    {
        "state_fips": ["12", "42", "24", "44", "25", "53", "27", "31", "38"],
        "state": ["FL", "PA", "MD", "RI", "MA", "WA", "MN", "NE", "ND"],
    }
)

# Keep only these states (an inner merge drops all other states)
mortality = pd.merge(mortality, states, on="state_fips", how="inner", validate="m:1")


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


# Same treated states, years and candidates as control_state_pretrends.py
cases = {
    "FL": (2009, ["PA", "MD", "RI", "MA"]),
    "WA": (2011, ["MN", "NE", "ND"]),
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