# Estimating the Impact of Opioid Control Policies in Florida and Washington

**Stakeholder:** This memo is written for the Director of a state Department of Health that is deciding whether to adopt opioid prescribing regulations similar to those introduced in Florida in 2010 and Washington in 2012. The Director has a public health background and is familiar with basic statistics, but is not a data scientist, and is mainly interested in whether these policies reduced opioid shipments and overdose deaths.

## Executive Summary
In 2010, Florida cracked down on "pill mills", clinics that handed out large amounts of opioid painkillers with little medical need. In 2012, Washington put new rules in place for doctors who prescribe opioids for long-term pain. For example, doctors must consult a pain specialist before giving high doses. This memo looks at whether these changes worked.

We look at two things. The first is opioid shipments: the amount of legal prescription painkillers, such as oxycodone and hydrocodone, shipped to pharmacies, hospitals and doctors in each county. This tells us how many opioids were being prescribed. The second is the number of drug overdose deaths, measured in counties with 100,000 or more residents, where the CDC reports nearly all death counts. We use data from 2006 to 2015.

To tell whether a change came from the policy and not from national trends, we compare each state with three similar states that did not make these changes: Michigan, Pennsylvania and Arizona for Florida, and Illinois, Oregon and North Carolina for Washington. Before the policies, these states had trends in shipments and deaths similar to Florida's and Washington's.

Florida experienced more favorable changes in both overdose mortality and drug shipments after the policy went into effect than its controls. Before 2010, its fitted shipment trend was increasing by approximately 146 MME per resident each year. Afterward, the trend declined by approximately 133 MME per resident each year. The control-group trend slowed but remained positive, changing from an increase of approximately 86 to 16 MME per resident annually. Florida’s shipment slope therefore shifted downward by approximately 208 MME per resident per year more than the controls’ slope.
Florida’s fitted mortality trend also changed direction, from an increase of approximately 0.9 to a decrease of approximately 0.2 deaths per 100,000 residents annually. In contrast, the control-group trend accelerated from an annual increase of approximately 0.5 to 1.2. The difference between these trend changes was approximately −1.8 deaths per 100,000 residents per year. However, Florida’s annual mortality rose again after 2013, which the straight fitted line does not fully capture.

Washington’s results, however, were less favorable. Its fitted shipment trend changed from increasing to decreasing, but the controls experienced a larger downward change in slope. Washington’s fitted mortality trend changed from slightly declining to increasing, while mortality growth also accelerated in the controls. Relative to the controls, Washington's death rate dropped by about 0.8 deaths per 100,000 in 2012, but afterwards rose by about 0.2 deaths per 100,000 per year faster than theirs. Both differences are small compared with the year-to-year movement in the rates.

Overall, Florida's fitted trends are consistent with more favorable outcomes relative to its controls, while Washington's comparisons do not show a consistent additional benefit from the policy going into effect. The qualifications that matter for those conclusions are below, in the limitations section: no control state matched Florida's pre-policy growth in shipments, and the mortality results cover counties with 100,000 or more residents, not small rural counties.
## Implications for Policymakers
Florida's fitted comparison suggests more favorable trends in opioid shipments and overdose mortality after its policy went into effect than those observed in the selected control states. Both its shipment and mortality trends reversed from increasing to decreasing, while the control states' shipment growth slowed and their death rates kept rising. Florida's death rate fell through 2013, then rose in 2014 and 2015 to about its 2010 level. That rise is two years, and the 2015 rate was still well below an extension of Florida's pre-policy increase. The fitted slope averages over the whole post-policy period, including that rise.

Washington demonstrates the importance of distinguishing a post-policy decline from a relative change in trends. Its fitted post-policy shipment decline was steeper than the control states' decline, but the controls experienced a larger downward shift from their earlier growth rate. Washington’s mortality trend became positive after 2012, and mortality growth also accelerated in the controls. The small and mixed differences between their mortality trends do not provide a consistent indication of a mortality benefit from its policy.

These findings support assessing both opioid distribution and overdose mortality when evaluating implementing policies. Lower MME shipped per resident does not by itself establish that overdose deaths will decline, because the death counts include overdoses from all drugs.
## Data

### Opioid Shipments
We measure opioid prescriptions using the Washington Post's release of the DEA's ARCOS database, which records every shipment of prescription opioids in the US. We kept sales to pharmacies, hospitals and practitioners, which are the places that supply patients, and dropped manufacturers, distributors and research labs. Shipments to addiction treatment centers and central fill pharmacies were set aside and used only in a robustness check. We converted every shipment to morphine milligram equivalents (MME), so different opioids can be added together, and summed them for each county and year from 2006 to 2015. Alaska is excluded.[^drugs]

[^drugs]: The data cover 14 prescription opioids: oxycodone, hydrocodone, fentanyl, buprenorphine, methadone, morphine, hydromorphone, oxymorphone, codeine, tapentadol, meperidine, powdered opium, levorphanol and dihydrocodeine.

### Overdose Deaths
We measure overdose mortality using county-level data from the CDC WONDER mortality database for 2006 to 2015. The outcome is the number of drug overdose deaths of all four intents (unintentional, suicide, homicide and undetermined), requested as a single combined total for each county and year. These figures cover overdoses from all drugs and are not limited to opioids. As with the shipment data, Alaska is excluded. We dropped 22 county-years for Virginia jurisdictions whose boundaries changed during the period (Bedford city and Clifton Forge) and harmonized the county code for Oglala Lakota County, South Dakota. 

Each observation in our data is one county in one year (a county-year), and the final dataset contains 31,128 county-years. 

Mortality is expressed as deaths per 100,000 residents, and state-level rates are population weighted, meaning that deaths and population are summed across counties before dividing.

**Suppressed death counts and the counties we study.**

To protect confidentiality, CDC suppresses any county-year count between 1 and 9. Zero counts and counts of 10 or more are reported, so every suppressed value is known to lie between 1 and 9. 37.3% of county-years in Florida and 44.9% in Washington are suppressed. Since suppression occurs almost entirely in small counties, these county-years account for only 4.5% of Florida's population and 8.5% of Washington's.

In counties with fewer than 25,000 residents in 2006, 79% of Florida's county-years and 72% of Washington's are suppressed, and three of these counties in each state are suppressed in all ten years. Estimating these counts would mean estimating most of the death series for small counties, and the entire series for some of them.

We therefore study only counties that had 100,000 or more residents in 2006, in both the treated and the control states. 2006 comes before both policies, and a county's population does not depend on its death counts, so the same counties stay in the analysis every year. The 33 Florida counties hold 93% of the state's population, and the 11 Washington counties hold 83%. Fewer than 2% of their county-years are suppressed in Florida, and none in Washington. In the control states, these counties hold 65% to 96% of the population, and 1% to 8% of their county-years are suppressed (Table A1). Our mortality results therefore describe larger counties, not small rural ones. We estimate the few remaining suppressed counts from counties of similar size (see the appendix) and report the results for all counties as a check.

### Population
To compare counties of different sizes, we divide shipments by county population from the US Census Bureau's annual county estimates (2000–2010 intercensal and 2010–2019 estimates). After matching, 3,048 of 3,115 counties appear in both datasets. The counties that drop out are mostly very small rural counties with no recorded shipments. State-level values are population weighted: we add up MME and population across counties first, then divide.

## Methods

### Choosing Control States
A before-and-after comparison would credit the policy with every other change in those same years. Two of those changes were national. Overdose deaths involving heroin rose sharply after 2010, and deaths involving synthetic opioids such as fentanyl rose after 2013 (Centers for Disease Control and Prevention [CDC], 2024). Prescribing was also slowing in states that passed no law like these. Comparing Florida and Washington with states that did not adopt these policies subtracts those shared shifts. A change that affected only Florida, or only Washington, remains in the estimate. The appendix shows each treated state on its own, before and after the policy. Those charts still mix the policy with the national changes. The estimates in the results subtract the control states.

We compare each treated state with states that did not adopt a similar opioid policy during the post-policy years, and that we expect would have followed a similar path in shipments and deaths had Florida or Washington not changed its rules. One set of control states is used for both outcomes, so the shipment and mortality results can be read together. A similar path before the policy is evidence that a control state shared those dynamics.

For Florida, the control states are Michigan, Pennsylvania, and Arizona. For Washington, they are Illinois, Oregon, and North Carolina. Oregon's monitoring program began in September 2011, before Washington's rule took effect. No candidate state matched Florida's rapid pre-policy growth in shipments. Washington's shipments flattened after 2008, while the shipments of the other candidate states kept rising. Both mismatches are discussed in the limitations section. The steps used to narrow the list, the rankings, and the states excluded for their own policies are in the appendix.

### Pre-Post and Difference-in-Differences
For each state, we fit one straight line to the yearly values before the policy and another after it. The pre-policy years are 2006 to 2009 for Florida and 2006 to 2011 for Washington. The three control states are pooled into one control group. The difference-in-differences estimate has two parts. The drop at the policy year is how much more the treated state's line shifted at the policy year than the control group's line. The change in yearly trend is how much more the treated state's slope changed than the control group's slope. The shaded bands in the figures are 95% confidence intervals. The full calculation and the sensitivity checks are described in the appendix.

## Results

### Opioid Shipments
**Florida.** Before the policy, opioid shipments in Florida were rising faster than in the control states (Michigan, Pennsylvania and Arizona). Shipments peaked in 2010 at about 1,620 MME per resident and then fell to about 960 by 2015, a 40% drop, while shipments in the control states kept rising by about 9%. Compared with the controls, Florida's shipments fell by about 208 MME per resident more each year after the policy. There was little change in the first year itself, which fits the timeline: Florida's measures were rolled out through 2010 and 2011.

**Washington.** We find no clear effect in Washington. Shipments fell slowly after 2012, from about 1,020 to 940 MME per resident, but shipments in the control states (Illinois, Oregon and North Carolina) also leveled off and declined. Washington's shipments had already started to flatten before the rule took effect in 2012, which may reflect early changes in prescribing after the law was passed in 2010.

Both results are similar when shipments to addiction treatment centers are included.

![Florida shipments DiD](outputs/shipments_did_FL.png)

*Figure 1. Opioid shipments per resident in Florida and the average of its control states. Florida's fitted trend turns downward after 2010, while the control states' trend keeps rising slowly.*

![Washington shipments DiD](outputs/shipments_did_WA.png)

*Figure 2. Opioid shipments per resident in Washington and the average of its control states. Both trends turn downward after 2012, and the control states turn down more, so the chart shows no additional decline in Washington.*

### Overdose Deaths

The mortality results below cover counties with 100,000 or more residents in 2006.

**Florida.** 

Before the policy, Florida's overdose death rate was rising by about 0.9 deaths per 100,000 residents per year, and the rates of the control states (Michigan, Pennsylvania and Arizona) were also rising, more slowly. 

After the policy, Florida's death rate stopped rising, while the control states' rates continued to increase. Relative to the control states, Florida's death rate fell by about 2.4 deaths per 100,000 in 2010, the first year of the policy. For each year after the policy, Florida's death rate grew by about 1.8 deaths per 100,000 less than the rates of the control states.

The annual rates do not follow that straight line the whole way. Florida's death rate fell from about 16.9 per 100,000 in 2009 to 12.6 in 2013, then rose to 13.4 in 2014 and 16.1 in 2015. The change in trend of about −1.8 deaths per 100,000 per year averages over 2010 to 2015, including that later rise. By 2015 the rate was near its 2010 level of about 16.3. Extending the pre-policy rise of about 0.9 deaths per 100,000 per year from 2009 would have put the 2015 rate near 22.

These estimates barely change when the remaining suppressed counts are set to 1 or to 9 (Table 1), and they are similar when all counties are included (Table 2). In the all-county data, the change in trend is also robust to the choice of control states: replacing Arizona with North Carolina, the next-ranked state, gives a nearly identical change in trend (-1.6), although the drop in 2010 is about half as large (-1.3). We therefore regard the change in Florida's trend as the more reliable finding, and the size of the immediate drop as less certain.

**Table 1. Difference-in-differences estimates for overdose deaths, counties with 100,000 or more residents (deaths per 100,000 residents)**

| State | Suppressed counts | Drop at the policy year | Change in yearly trend |
|---|---|---|---|
| Florida | Estimated | -2.4 | -1.8 |
| Florida | Set to 1 | -2.3 | -1.8 |
| Florida | Set to 9 | -2.4 | -1.8 |
| Washington | Estimated | -0.8 | +0.2 |
| Washington | Set to 1 | -0.8 | +0.2 |
| Washington | Set to 9 | -0.8 | +0.2 |

![Florida overdose deaths difference-in-differences](outputs/mortality_did_FL_large.png)

*Figure 3. Overdose deaths per 100,000 residents in Florida and the average of its control states, counties with 100,000 or more residents. Florida's death rate falls after 2010, while the control states' rate keeps rising.*

**Washington.** 

We find no clear change in overdose deaths in Washington. Relative to the control states (Illinois, Oregon and North Carolina), Washington's death rate fell by about 0.8 deaths per 100,000 in 2012, but afterwards it rose by about 0.2 deaths per 100,000 per year faster than theirs. Both differences are small, they point in opposite directions, and the confidence bands for Washington and the control states overlap substantially after 2012. When all counties are included, the change in trend is close to zero and its sign depends on how suppressed counts are treated (Table 2).

![Washington overdose deaths difference-in-differences](outputs/mortality_did_WA_large.png)

*Figure 4. Overdose deaths per 100,000 residents in Washington and the average of its control states, counties with 100,000 or more residents. Both rates rise after 2012 at similar speeds, and their confidence bands overlap.*

**Table 2. Difference-in-differences estimates for overdose deaths, all counties (deaths per 100,000 residents)**

| State | Suppressed counts | Drop at the policy year | Change in yearly trend |
|---|---|---|---|
| Florida | Estimated | -2.2 | -1.6 |
| Florida | Set to 1 | -2.0 | -1.6 |
| Florida | Set to 9 | -2.0 | -1.5 |
| Washington | Estimated | -0.4 | +0.05 |
| Washington | Set to 1 | -0.2 | +0.1 |
| Washington | Set to 9 | -0.7 | -0.1 |

## Limitations

- **Deaths cover all drugs.**

The mortality counts include overdoses from every drug, and our data do not identify which drug was involved. Nationally, deaths involving heroin rose rapidly from 2010, and deaths involving synthetic opioids such as fentanyl from 2013 (Centers for Disease Control and Prevention [CDC], 2024). A policy can cut prescription shipments while deaths from illicit opioids move the mortality rate the other way. The control states account for the part of that national rise they share with Florida and Washington.

- **The mortality results cover larger counties only.**

Counties with fewer than 100,000 residents in 2006 are left out of the mortality analysis because most of their death counts are suppressed. The results describe counties that hold 93% of Florida's population and 83% of Washington's. If the policies affected overdose deaths differently in small rural counties, our results would not show it. With all counties included, Florida's result is similar (Table 2), while Washington's change in trend is close to zero and its sign depends on how suppressed counts are treated.

- **No control state matched Florida's pre-policy shipment growth.**

Before 2010, Florida's shipments were rising faster than in any candidate state. The shipment comparison still subtracts the control states' later change, but the pre-policy evidence that those states shared Florida's shipment path is weak.

- **Washington's shipments had already flattened.**

Washington's shipments flattened after 2008, before the 2012 rule, while the candidate states' shipments kept rising. Prescribers may have started changing practice after the 2010 legislation. If so, part of Washington's shipment change sits in the pre-policy period, and the comparison understates it.

## Appendix: Pre-Post Comparisons
These charts show each treated state on its own. They do not subtract the national changes that the control states account for.

![Florida shipments pre-post](outputs/shipments_prepost_FL.png)

*Figure A1. Opioid shipments per resident in Florida before and after the 2010 policy.*

![Washington shipments pre-post](outputs/shipments_prepost_WA.png)

*Figure A2. Opioid shipments per resident in Washington before and after the 2012 policy.*

![Florida overdose deaths pre-post](outputs/mortality_prepost_FL_large.png)

*Figure A3. Overdose deaths per 100,000 residents in Florida before and after the 2010 policy, counties with 100,000 or more residents.*

![Washington overdose deaths pre-post](outputs/mortality_prepost_WA_large.png)

*Figure A4. Overdose deaths per 100,000 residents in Washington before and after the 2012 policy, counties with 100,000 or more residents.*

## Appendix: How the Estimates Are Calculated

We measure county-level opioid shipments as total MME shipped divided by county population. For the state-level charts, we add up MME and population across included counties, then divide total MME by total population. State overdose mortality is computed similarly by dividing the total reported and estimated overdose deaths by the population and multiplying by 100,000 to get deaths per 100,000 residents. Only counties with 100,000 or more residents in 2006 are included in the mortality rates. The mortality numbers include overdoses involving any type of drug, not solely opioids.

Florida's pre-policy period is from 2006-2009, and its post policy period is from 2010-2015. Washington's pre-policy period is from 2006-2011, and its post policy period is from 2012-2015. For each outcome, we fit separate straight lines before and after policy using ordinary least squares regression. Each line uses every annual observation within its period. The shaded areas show 95% confidence intervals around the fitted average trends. For mortality, these intervals do not account for uncertainty from estimating suppressed death counts.

We calculate a fitted level change and a slope change. The level change equals the post-policy line’s predicted value at the policy year minus the pre-policy line’s predicted value at that same year. This requires extending the pre-policy line to the policy year; it is not simply the observed change between consecutive years. The slope change equals the post-policy slope minus the pre-policy slope.

Florida’s controls are Michigan, Pennsylvania, and Arizona. Washington’s controls are Illinois, Oregon, and North Carolina. We pool the three controls’ state-year observations and fit a shared pre-policy line and a shared post-policy line. Each state-year observation receives equal weight. Although each state’s rate reflects its counties’ combined population, larger control states do not receive additional weight in these regressions.

For the difference-in-differences comparisons, we subtract the control-group level change from the treated-state level change and separately subtract the control-group slope change from the treated-state slope change. For example, Florida’s shipment slope shifted downward by 278.63 MME per resident per year, while the control-group slope shifted downward by 70.24. The difference was −208.39 MME per resident per year. 

We repeat the mortality analysis with every remaining suppressed count set to 1 death and then to 9 deaths, and again with all counties included. These are sensitivity checks, not bounds on every possible policy-effect estimate. We also repeat the shipment analysis including addiction treatment facilities and central-fill pharmacies excluded from the main sample.

## Appendix: Suppressed Death Counts

**Estimating suppressed counts.** We estimated suppressed counts using counties of similar size in the same state and policy period. Counties were classified as small (under 25,000 residents), medium (25,000 to 99,999) or large (100,000 or more). For each combination of state, period (before or after the policy) and size class, we calculated the death rate among counties with reported counts, and applied that rate to the population of each suppressed county. Estimated values were bounded to the range 1 to 9. Where a group contained no reported counties, we used the state's death rate for that period. The mean estimated value per state ranges from approximately 4 to 7 deaths. Because any estimate rests on assumptions, we repeated the full analysis with all suppressed counts set to the minimum (1) and the maximum (9) possible values. As the true counts must lie between these two extremes, any conclusion that holds under both is not sensitive to how the suppressed counts are estimated. In the main analysis, which uses counties with 100,000 or more residents, few counts are suppressed, so the three versions give nearly identical results (Table 1).

**Table A1. Counties with 100,000 or more residents in 2006**

| State | Number of counties | Share of state population | Share of county-years suppressed |
|---|---|---|---|
| Florida | 33 | 93% | 1.5% |
| Michigan | 21 | 79% | 7.6% |
| Pennsylvania | 30 | 86% | 5.7% |
| Arizona | 9 | 96% | 2.2% |
| Washington | 11 | 83% | 0.0% |
| Illinois | 19 | 83% | 7.9% |
| Oregon | 9 | 75% | 1.1% |
| North Carolina | 25 | 65% | 6.0% |

**Table A2. Counties with fewer than 25,000 residents in 2006**

| State | Number of counties | Share of county-years suppressed | Counties suppressed in all ten years |
|---|---|---|---|
| Florida | 15 | 79% | 3 |
| Michigan | 25 | 74% | 5 |
| Pennsylvania | 7 | 64% | 0 |
| Arizona | 2 | 85% | 0 |
| Washington | 12 | 72% | 3 |
| Illinois | 50 | 64% | 2 |
| Oregon | 15 | 59% | 3 |
| North Carolina | 26 | 78% | 6 |

## Appendix: Choosing Control States

Following the project guidelines, we selected at least three control states for each treated state. This appendix records how that list was narrowed. States were kept only if they did not adopt a similar opioid policy in the post-policy years. Among the states that remained, a closer pre-policy path was treated as evidence of shared dynamics, and the three states with the closest paths were kept.

**Pre-policy trends and suppressed counts.**

We refer to the states considered during selection as candidate states; only the three states selected for each treated state become control states.
We compared trends over the pre-policy years (2006 to 2009 for Florida and 2006 to 2011 for Washington).
For each candidate state, we fit a linear trend to its annual values and compared the slope with that of the treated state.
Shipments were measured in MME per resident and mortality in deaths per 100,000 residents, the same units used in the difference-in-differences analysis.
Because suppressed death counts cannot be recovered, we calculated each state's mortality trend twice, with all suppressed counts set to 1 (the lowest possible value) and to 9 (the highest possible value).
The true trend lies between these two versions.
Our initial ranking compared candidate states using only the low version.
However, a candidate state that matches the treated state only under the assumption of few hidden deaths may not match if the actual true counts are higher, and this cannot be verified.
We therefore adopted a stricter criterion.
For each candidate state, we took the larger of its two slope differences (low and high), so that a candidate state ranks well only if it matches the treated state under both assumptions.

**Selection procedure.** We selected control states in four steps:

1. We started with all states in our data (49 states and the District of Columbia; Alaska is excluded), and removed Florida, Washington and the District of Columbia, leaving 47 states.
2. We removed states that adopted their own opioid policies during the treated state's post-policy years (2010 to 2014 for Florida and 2012 to 2014 for Washington).

    We checked three policy types for every state:
- the start of a prescription drug monitoring program (PDMP)
- laws requiring prescribers to check the PDMP before prescribing
- pain clinic laws (Horwitz et al., 2021; Rutkow et al., 2017)

    We also excluded states with other relevant changes identified by our team, such as naloxone access laws. Changes that took effect only in 2015, the final year of our data, were retained and are noted where relevant. The excluded states are listed in Table A5.

3. We removed states whose mortality trend cannot be assessed reliably because a large share of their counts is suppressed, defined as an average gap of more than 5 deaths per 100,000 between the high and low versions.
4. We ranked the remaining states separately on shipments and on mortality (1 indicating the closest match to the treated state), added the two ranks, and selected the three states with the lowest totals. Ties were broken by the smaller mortality difference. A low total requires a close match on both outcomes.

**Table A3. Number of candidate states remaining after each step**

| Step | Florida | Washington |
|---|---|---|
| States in our data | 50 | 50 |
| Remove Florida, Washington and the District of Columbia | 47 | 47 |
| Remove states with their own policy changes | 17 | 23 |
| Remove states with too many suppressed death counts | 7 | 10 |
| Select the three highest-ranked states | 3 | 3 |

**Notes on the selected states.**

- *Michigan* has almost the same pre-policy mortality trend as Florida and the second-closest shipment trend.
- *Pennsylvania* has the closest shipment trend and the second-closest mortality trend, with few suppressed counts. Its requirement that prescribers check the PDMP took effect in June 2015, affecting at most the final year of our data.
- *Arizona* ranks third on shipments and fourth on mortality, with few suppressed counts.
- *Illinois* has almost exactly the same pre-policy shipment trend as Washington (an increase of 30.4 versus 30.0 MME per resident per year) and the second-closest mortality trend. Its level of shipments is much lower than Washington's, but the difference-in-differences design compares changes rather than levels.
- *Oregon* ranks third on both outcomes. Its PDMP began in September 2011, before Washington's policy took effect.
- *North Carolina* ranks second on shipments and fourth on mortality.

Ranking mortality by the low version alone produces the same six states, so the selection does not depend on the stricter criterion.

**Table A4a. Florida: ranking of candidate states** (differences from Florida's pre-policy slope; shipments in MME per resident per year, mortality in deaths per 100,000 per year, using the larger of the low and high differences)

| State | Shipment difference | Mortality difference | Shipment rank | Mortality rank | Total | Result |
|---|---|---|---|---|---|---|
| Michigan | 65.5 | 0.00 | 2 | 1 | 3 | Selected |
| Pennsylvania | 35.0 | 0.11 | 1 | 2 | 3 | Selected |
| Arizona | 77.9 | 0.65 | 3 | 4 | 7 | Selected |
| North Carolina | 102.8 | 0.38 | 6 | 3 | 9 | |
| South Carolina | 93.3 | 0.71 | 5 | 6 | 11 | |
| Connecticut | 82.0 | 1.02 | 4 | 7 | 11 | |
| Illinois | 119.2 | 0.71 | 7 | 5 | 12 | |

**Table A4b. Washington: ranking of candidate states**

| State | Shipment difference | Mortality difference | Shipment rank | Mortality rank | Total | Result |
|---|---|---|---|---|---|---|
| Illinois | 0.4 | 0.18 | 1 | 2 | 3 | Selected |
| Oregon | 24.5 | 0.20 | 3 | 3 | 6 | Selected |
| North Carolina | 23.5 | 0.38 | 2 | 4 | 6 | Selected |
| Connecticut | 34.9 | 0.17 | 7 | 1 | 8 | |
| South Carolina | 30.8 | 0.48 | 4 | 5 | 9 | |
| Arizona | 31.5 | 0.63 | 6 | 6 | 12 | |
| Nevada | 31.4 | 1.22 | 5 | 10 | 15 | |
| Michigan | 50.8 | 0.64 | 9 | 7 | 16 | |
| Ohio | 41.4 | 0.83 | 8 | 8 | 16 | |
| Pennsylvania | 72.4 | 1.02 | 10 | 9 | 19 | |

![Florida control states: pre-policy trends and fitted lines](outputs/proposed_controls_FL_fitted.png)

*Figure A5. Pre-policy shipment and mortality trends for Florida and its control states, with fitted lines.*

![Washington control states: pre-policy trends and fitted lines](outputs/proposed_controls_WA_fitted.png)

*Figure A6. Pre-policy shipment and mortality trends for Washington and its control states, with fitted lines.*

**Table A5. States excluded for their own policy changes**

| State | Policy change | Excluded for |
|---|---|---|
| Alabama | Pain clinic law, 2013 | Florida, Washington |
| Arkansas | PDMP began May 2013 | Florida, Washington |
| California | Naloxone access law, 2013 | Florida, Washington |
| Delaware | PDMP began August 2012 | Florida, Washington |
| Georgia | PDMP and pain clinic law, 2013 | Florida, Washington |
| Hawaii | PDMP began February 2012 | Florida, Washington |
| Kansas | PDMP began April 2011 | Florida |
| Kentucky | Prescriber check requirement and pain clinic law, 2012 | Florida, Washington |
| Louisiana | Prescriber check requirement, August 2014 | Florida, Washington |
| Maine | Prescriber enrollment requirement, 2014 | Florida, Washington |
| Maryland | PDMP began December 2013 | Florida, Washington |
| Massachusetts | PDMP began January 2011; prescriber check requirement, December 2014 | Florida, Washington |
| Minnesota | PDMP began April 2010 | Florida |
| Mississippi | Pain clinic law, 2011 | Florida |
| Montana | PDMP began October 2012 | Florida, Washington |
| Nevada | PDMP began February 2011 | Florida |
| New Hampshire | PDMP began October 2014 | Florida, Washington |
| New Jersey | PDMP began January 2012 | Florida, Washington |
| New Mexico | Prescriber check requirement, February 2013 | Florida, Washington |
| New York | PDMP and prescriber check requirement (I-STOP), 2013 | Florida, Washington |
| Ohio | Pain clinic law, 2011 | Florida |
| Oregon | PDMP began September 2011 | Florida |
| Rhode Island | PDMP began September 2012 | Florida, Washington |
| South Dakota | PDMP began March 2012 | Florida, Washington |
| Tennessee | Pain clinic law, 2012; prescriber check requirement, April 2013 | Florida, Washington |
| Texas | Pain clinic law, 2010; PDMP began August 2012 | Florida, Washington |
| Vermont | Prescriber check requirement, November 2013 | Florida, Washington |
| West Virginia | Prescriber check requirement and pain clinic law, 2012 | Florida, Washington |
| Wisconsin | PDMP began June 2013 | Florida, Washington |
| Wyoming | PDMP began July 2013 | Florida, Washington |

## References

Horwitz, J. R., Davis, C., McClelland, L., Fordon, R., and Meara, E. (2021). The importance of data source in prescription drug monitoring program research. *Health Services Research*, 56(2), 268-274. https://pmc.ncbi.nlm.nih.gov/articles/PMC7968938

Rutkow, L., Vernick, J. S., and Alexander, G. C. (2017). More states should regulate pain management clinics to promote public health. *American Journal of Public Health*, 107(2), 240-243. https://pmc.ncbi.nlm.nih.gov/articles/PMC5227936

Centers for Disease Control and Prevention. (2024). Understanding the opioid overdose epidemic. https://www.cdc.gov/overdose-prevention/about/understanding-the-opioid-overdose-epidemic.html
