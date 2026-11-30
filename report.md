# Estimating the Impact of Opioid Control Policies in Florida and Washington

## Executive Summary

## Implications for Policymakers

## Data

### Opioid Shipments
We measure opioid prescriptions using the Washington Post's release of the DEA's ARCOS database, which records every shipment of prescription opioids in the US. We kept sales to pharmacies, hospitals and practitioners, which are the places that supply patients, and dropped manufacturers, distributors and research labs. Shipments to addiction treatment centers and central fill pharmacies were set aside and used only in a robustness check. We converted every shipment to morphine milligram equivalents (MME), so different opioids can be added together, and summed them for each county and year from 2006 to 2015. Alaska is excluded.

### Overdose Deaths

### Population
To compare counties of different sizes, we divide shipments by county population from the US Census Bureau's annual county estimates (2000–2010 intercensal and 2010–2019 estimates). After matching, 3,048 of 3,115 counties appear in both datasets. The counties that drop out are mostly very small rural counties with no recorded shipments. State-level values are population weighted: we add up MME and population across counties first, then divide.

## Methods

### Choosing Control States

### Pre-Post and Difference-in-Differences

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