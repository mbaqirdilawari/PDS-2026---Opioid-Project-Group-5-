# Estimating the Impact of Opioid Control Policies
 
IDS 720 Practical Data Science.
 
Team:
 
- Gaston Grant
- Zilu Jin
- Muhammad Baqir

We estimate the effect of Florida's opioid policy (February 2010) and Washington's opioid policy (January 2012) on opioid shipments and overdose deaths, using pre-post and difference-in-differences comparisons with control states. The write-up is in `report.md`.
 
## Data
 
| Data | Source | Location |
|---|---|---|
| Opioid shipments | DEA ARCOS database, Washington Post release | `arcos_all.tsv`, kept outside the repository (about 18 GB) |
| Overdose deaths | CDC WONDER, Underlying Cause of Death, 2006 to 2015 | `data/overdose_county_year_2006_2015.tsv` |
| Population | US Census Bureau county estimates | `data/county_population_2000_2010.csv`, `data/county_population_2010_2019.csv` |
 
Source files are never modified. Intermediate files are saved as parquet and stored with git-lfs.
 
## Setup
 
1. Clone the repository.
2. Run `git lfs pull` to download the parquet files.
3. Install Python 3 with `pandas`, `pyarrow`, `matplotlib` and `statsmodels`.
## Pipeline
 
Run the scripts in this order. Step 1 needs the raw ARCOS file. All later steps can be run from the parquet files in the repository.
 
| Step | Script | Reads | Writes |
|---|---|---|---|
| 1 | `arcos.py` | `arcos_all.tsv` | `arcos_main.parquet`, `arcos_separate.parquet`, `arcos_processing_summary.csv`, `arcos_missing_mme_chunk_*.csv` |
| 2 | `prepare_shipments.py` | `arcos_main.parquet`, `arcos_separate.parquet` | `arcos_county_year.parquet`, `arcos_county_year_with_separate.parquet` |
| 3 | `prepare_population.py` | Census CSV files | `county_population_2006_2015.parquet` |
| 4 | `merge_population.py` | county shipments and population | `opioid_shipments_per_capita.parquet` |
| 5 | `merge_population_sensitivity.py` | county shipments with treatment centers and population | `opioid_shipments_per_capita_with_separate.parquet` |
| 6 | `mortality.py` | CDC mortality file, county population | `mortality_county_year.parquet`, `mortality_excluded_records.csv` |
| 7 | `choose_controls.py` | shipments and mortality | control state rankings, funnels and charts in `outputs/` |
| 8 | `mortality_analysis.py` | mortality | mortality pre-post and DiD charts and results in `outputs/`, for counties with 100,000 or more residents and for all counties |
| 9 | `shipment_analysis.py` | shipments | shipment pre-post and DiD charts and results in `outputs/` |
 
## Supporting scripts
 
These were used to explore and check the data. They are not needed to reproduce the results.
 
| Script | Purpose |
|---|---|
| `exploratory.py` | First look at a sample of the ARCOS file |
| `check_arcos.py` | Checks on the processed ARCOS files |
| `compare_shipments.py` | Compares shipments with and without treatment centers |
| `control_state_pretrends.py` | Early shipment trend charts for candidate control states |
| `mortality_pretrends.py` | Early mortality trend charts and rankings for candidate control states |
 
## Outputs
 
All charts and results tables are in `outputs/`:
 
| Files | Contents |
|---|---|
| `control_funnel_*.png`, `control_ranking_*.csv`, `proposed_controls_*.png` | Control state selection |
| `mortality_did_*.png`, `mortality_prepost_*.png`, `mortality_did_results.csv` | Overdose death results (`_large` files use counties with 100,000 or more residents, the others use all counties; `_low` and `_high` files set hidden counts to 1 and 9) |
| `shipments_did_*.png`, `shipments_prepost_*.png`, `shipments_did_results.csv` | Opioid shipment results |
| `mortality_state_year.csv`, `mortality_state_year_large.csv` | Deaths per 100,000 by state and year, for all counties and for counties with 100,000 or more residents |
| `mortality_large_counties.csv`, `mortality_small_counties.csv` | Number of large and small counties per state, the population they cover, and how many of their counts are hidden |
 