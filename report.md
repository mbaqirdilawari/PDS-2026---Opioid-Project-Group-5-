# Estimating the Impact of Opioid Control Policies in Florida and Washington

## Executive Summary
In this project we are examining the changes in opioid shipments and all-drug overdose mortality following Florida's 2010 and Washington's 2012 policy changes. We use data from 2006 through 2015, and compare each treated state with three control states with similar pre-policy trends in opioid shipments and overdose mortality, policy-history, and the extent of mortality suppression. These control states are Michigan, Pennsylvania, and Arizona for Florida and Illinois, Oregon, and North Carolina for Washington.

Florida experienced more favorable changes in both overdose mortality and drug shipments after the policy went into effect than its controls. Before 2010, its fitted shipment trend was increasing by approximately 146 MME per resident each year. Afterward, the trend declined by approximately 133 MME per resident each year. The control-group trend slowed but remained positive, changing from an increase of approximately 86 to 16 MME per resident annually. Florida’s shipment slope therefore shifted downward by approximately 208 MME per resident per year more than the controls’ slope.
Florida’s fitted mortality trend also changed direction, from an increase of approximately 0.76 to a decrease of 0.22 deaths per 100,000 residents annually. In contrast, the control-group trend accelerated from an annual increase of approximately 0.44 to 1.07. The difference between these trend changes was approximately −1.61 deaths per 100,000 residents per year. However, Florida’s annual mortality rebounded after 2013, which the straight fitted line does not fully capture.

Washington’s results, however, were less favorable. Its fitted shipment trend changed from increasing to decreasing, but the controls experienced a larger downward change in slope. Washington’s fitted mortality trend changed from slightly declining to increasing, while mortality growth also accelerated in the controls. Their mortality slope changes differed by only approximately 0.05 deaths per 100,000 residents per year, and the direction of this difference changed across the suppressed-count scenarios.

Overall, Florida's fitted trends are consistent with more favorable outcomes relative to its controls, while Washington's comparisons do not show a consistent additional benefit from the policy going into effect. Differences in pre-policy trends, suppressed death count uncertainty, and other opioid-related policies limit the causal interpretation.
## Implications for Policymakers
Florida's fitted comparison suggests more favorable trends in opioid shipments and overdose mortality after its policy went into effect than those observed in the selected control states. Both its shipment and mortality trends reversed from increasing to decreasing, while the control-group growth slowed but remained positive. It should be noted that Florida's mortality rebounded after 2013, indicating that the initial decline was not sustained throughout the entire study period.

Washington demonstrates the importance of distinguishing a post-policy decline from a relative change in trends. Its fitted post-policy shipment decline was steeper than the control states' decline, but the controls experienced a larger downward shift from their earlier growth rate. Washington’s mortality trend became positive after 2012, and mortality growth also accelerated in the controls. The small difference between their mortality slope changes, together with its sensitivity to suppressed-count assumptions, does not provide a consistent indication of a mortality benefit from its policy.

These findings support assessing both opioid distribution and overdose mortality when evaluating implementing policies. Lower MME shipped per resident does not by itself establish that overdose deaths will decline. Some control states introduced monitoring changes, prescribing guidelines, or expanded naloxone access and overdose-response protections. These measures differed from the specific restrictions examined in Florida and Washington, but could still affect the outcomes. The analysis therefore cannot isolate individual policy components or confidently attribute all observed changes to the policies.
## Data

### Opioid Shipments
We measure opioid prescriptions using the Washington Post's release of the DEA's ARCOS database, which records every shipment of prescription opioids in the US. We kept sales to pharmacies, hospitals and practitioners, which are the places that supply patients, and dropped manufacturers, distributors and research labs. Shipments to addiction treatment centers and central fill pharmacies were set aside and used only in a robustness check. We converted every shipment to morphine milligram equivalents (MME), so different opioids can be added together, and summed them for each county and year from 2006 to 2015. Alaska is excluded.

### Overdose Deaths

### Population
To compare counties of different sizes, we divide shipments by county population from the US Census Bureau's annual county estimates (2000–2010 intercensal and 2010–2019 estimates). After matching, 3,048 of 3,115 counties appear in both datasets. The counties that drop out are mostly very small rural counties with no recorded shipments. State-level values are population weighted: we add up MME and population across counties first, then divide.

## Methods

### Choosing Control States

### Pre-Post and Difference-in-Differences
We measure county-level opioid shipments as total MME shipped divided by county population. For the state-level charts, we add up MME and population across included counties, then divide total MME by total population. State overdose mortality is computed similarly by dividing the total reported and estimated overdose deaths by the population and multplying by 100,000 to get deaths per 100,000 residents. The mortality numbers include overdoses involving any type of drug, not solely opioids.

Florida's pre-policy period is from 2006-2009, and its post policy period is from 2010-2015. Washington's pre-policy period is from 2006-2011, and its post policy period is from 2012-2015. For each outcome, we fit separate straight lines before and after policy using ordinary least squares regression. Each line uses every annual observation within its period. The shaded areas show 95% confidence intervals around the fitted average trends. For mortality, these intervals do not account for uncertainty from estimating suppressed death counts.

We calculate a fitted level change and a slope change. The level change equals the post-policy line’s predicted value at the policy year minus the pre-policy line’s predicted value at that same year. This requires extending the pre-policy line to the policy year; it is not simply the observed change between consecutive years. The slope change equals the post-policy slope minus the pre-policy slope.

Florida’s controls are Michigan, Pennsylvania, and Arizona. Washington’s controls are Illinois, Oregon, and North Carolina. We pool the three controls’ state-year observations and fit a shared pre-policy line and a shared post-policy line. Each state-year observation receives equal weight. Although each state’s rate reflects its counties’ combined population, larger control states do not receive additional weight in these regressions.

For the difference-in-differences comparisons, we subtract the control-group level change from the treated-state level change and separately subtract the control-group slope change from the treated-state slope change. For example, Florida’s shipment slope shifted downward by 278.63 MME per resident per year, while the control-group slope shifted downward by 70.24. The difference was −208.39 MME per resident per year. 

We repeat the mortality analysis with every suppressed count assigned 1 death and then 9 deaths. These are sensitivity scenarios, not bounds on every possible policy-effect estimate. We also repeat the shipment analysis including addiction treatment facilities and central-fill pharmacies excluded from the main sample. 
## Results

### Opioid Shipments
**Florida.** Before the policy, opioid shipments in Florida were rising faster than in the control states (Michigan, Pennsylvania and Arizona). Shipments peaked in 2010 at about 1,620 MME per resident and then fell to about 960 by 2015, a 40% drop, while shipments in the control states kept rising by about 9%. Compared with the controls, Florida's shipments fell by about 208 MME per resident more each year after the policy. There was little change in the first year itself, which fits the timeline: Florida's measures were rolled out through 2010 and 2011.

**Washington.** We find no clear effect in Washington. Shipments fell slowly after 2012, from about 1,020 to 940 MME per resident, but shipments in the control states (Illinois, Oregon and North Carolina) also leveled off and declined. Washington's shipments had already started to flatten before the rule took effect in 2012, which may reflect early changes in prescribing after the law was passed in 2010.

Both results are similar when shipments to addiction treatment centers are included.

![Florida shipments DiD](outputs/shipments_did_FL.png)

![Washington shipments DiD](outputs/shipments_did_WA.png)

### Overdose Deaths

## Limitations

## Appendix: Pre-Post Comparisons
![Florida shipments pre-post](outputs/shipments_prepost_FL.png)

![Washington shipments pre-post](outputs/shipments_prepost_WA.png)