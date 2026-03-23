# HUD HMIS Python Module

## Overview
`hud_hmis.py` is a Python module designed for handling APR (Annual Performance Report) calculations for HUD HMIS (Homeless Management Information System) data. It provides structured classes to process data efficiently based on project types and allows us to easily get commonly used statistics for our reporting.

## Classes

### BaseCalcs
The `BaseCalcs` class is the foundational class for all APR calculations. It organizes data, applies filtering, and creates columns to be used in later calculations.

#### Attributes:
- `df`: DataFrame from FSI Quarterly Presentation.
- `cls_df`: Current Living Situations DataFrame (not used in `BaseCalcs`).
- `project_type`: The type of HUD project.
- `report_start_date`: Start date for the reporting period.
- `report_end_date`: End date for the reporting period.
- `project_type_code_dict`: Dictionary mapping project types to their respective codes.
- `statistics`: Basic dictionary containing pre-calculated statistics such as `Total Clients Served` (This will be overwritten by `GroupClass`).

#### Methods:
- `setDatetimeCols()`: Converts relevant columns to datetime format.
- `reportingPerFilter()`: Filters data based on the reporting period.
- `StartedInReportingPeriod()`, `ExitedInReportingPeriod()`, `AgeCalculation()`, `LOS()`, etc.: Various methods for processing and categorizing data.

---
### GroupClass
The `GroupClass` class extends `BaseCalcs` and introduces additional data processing for group-based analysis. It allows for filtering and categorizing data across multiple DataFrames.

#### Additional Attributes:
- `cls_df`: Current Living Situations DataFrame.
- `voucher_df`, `rcc_df`, `services_df`: Additional DataFrames containing additional data for FSI Vouchers, RCC, and services from the Active Clients Report.

#### Additional Methods:
- `HousedIn()`, `NewlyHousedIn()`, `ExitedToShelter()`, `ExitedToHousing()`, `PositiveExits()`, etc.: Methods that categorize and process data similarly to those found in `BaseCalcs`.

#### Statistics Dictionary
The `statistics` dictionary in `GroupClass` extends the base calculations and includes the following key metrics:

- **Served:** The number of unique clients in the dataset.
- **Length of Stay (LOS):** The average and median duration of a client’s stay in the program.
- **Length to Housing (LTH):** The average and median time it took for a client to be housed after enrollment.
- **Housed Clients:** Clients who were placed into permanent housing.
- **Newly Housed Clients:** Clients who entered permanent housing for the first time within the reporting period.
- **Exited to Shelter:** Clients who exited into a shelter situation.
- **Exited to Housing:** Clients who exited into a housing situation.
- **Retention Rate:** Percentage of clients who remained housed over a defined follow-up period. 
- **And many others!**

These statistics help summarize program performance and client outcomes based on HUD HMIS data.

---
## Function: GroupFactory
`GroupFactory` generates `GroupClass` objects by filtering and categorizing data based on groups (defined by us) and project types (defined by HUD).

### Parameters:
- `df`: FSI Quarterly Presentation data.
- `report_start_date`, `report_end_date`: Strings representing the reporting period.
- `group_dict`: Dictionary defining FSI groups (programs) and filters.
- `cls_df`, `voucher_df`, `rcc_df`, `services_df`: Additional DataFrames used in `GroupClass`.
- `group_key`: The column used to group data.

### Returns:
- A dictionary of `GroupClass` objects, each corresponding to a defined group of FSI programs.

---
## Usage Example
```python
from hud_hmis import GroupFactory

groups = GroupFactory(df, '2024-01-01', '2024-12-31', group_dict, cls_df, voucher_df, rcc_df, services_df)
```
This example initializes a set of `GroupClass` objects for the given dataset and reporting period.

---
## Obtaining Data
Getting your dataset right is essential to properly taking advantage of `hud_hmis.py`. We have standardized data extraction into its own Python module: `data_sources.py`.

`data_sources.py` can be found in the `data` folder.  
An example of using it to pull data from Looker and generate a `hud_hmis` object with `GroupFactory` can be found here:  
[APR Standardization/testing_pull_fancy_groups_data.ipynb](https://lab.friendshipshelter.org/data/Data-Shelter/-/blob/main/APR%20Standardization/testing_pull_fancy_groups_data.ipynb)
