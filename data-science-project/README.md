# Macao tourism recovery

**CISC7204, Class D, Team 05** · Data analysis accompanying Yang Ruoxi’s personal portfolio

By 2025, had visitor arrivals and hotel use in Macao both returned to their 2019 levels? Total arrivals reached 40.07 million, up 1.68% from 2019. Same-day trips accounted for the increase. Overnight trips fell by 2.09 million over the same interval.

The team’s semester project examines 108 months from January 2017 to December 2025. It compares calendar months across three periods, 2017–2019, 2020–2022, and 2023–2025. This repository reproduces its focused **2019 versus 2025 annual comparison**. The endpoint analysis is complete.

## Visitors

![2019 and 2025 annual arrivals, divided into same-day and overnight trips.](figures/visitor-trips.png)

Same-day trips rose from 20,773,482 to 23,524,943 (+13.25%). Overnight trips fell from 18,632,699 to 16,544,417 (−11.21%). Same-day trips therefore increased from 52.7% to 58.7% of all arrivals. DSEC counts visits, so a person who enters Macao several times can appear more than once.

## Fewer overnight trips, more hotel check-ins

![Annual hotel guest registrations rose from 14.10 to 14.56 million, while official annual room occupancy fell from 90.8% to 89.4%.](figures/accommodation.png)

From 2019 to 2025, overnight visitor trips fell by 2,088,282 (−11.21%) and hotel guest registrations rose by 457,450 (+3.24%). The first series counts visitor trips that include a night in Macao. The second counts guest check-ins at hotels. These two annual observations show the size of the changes but cannot establish why the two measures moved in opposite directions.

The official annual guest-room occupancy rate fell from 90.8% to 89.4%, a decline of 1.4 percentage points.

## Methods and inputs

[annual_endpoints.csv](data/annual_endpoints.csv) contains two rows, one per year. It reproduces the annual values printed in Team 05’s analysis and was checked against the official publications below. The script verifies that same-day and overnight trips sum to total arrivals in each year and that occupancy lies between 0 and 100%.

For each count, percentage change is `100 × (2025 value / 2019 value − 1)`. Same-day share divides same-day trips by all arrivals in the same year. The occupancy difference subtracts the two **official annual rates**. Some figures in the wider team study use a three-year baseline or monthly averages and answer different questions.

### Source and reuse

The Macao Statistics and Census Service (DSEC) compiled the statistics. DSEC permits reproduction of these statistics with attribution. The figures here were drawn from the values in the CSV. Retain the source acknowledgement when reusing them. [DSEC publication and reuse notice, page 1](https://www.dsec.gov.mo/getAttachment/6f2ee4a2-c379-47a4-ad95-3dfb6c85caf0/E_TUR_FR_2025_Q4.aspx)

- The 2019 visitor release gives the exact whole-year total and both types of trips. [DSEC visitor arrivals for December 2019](https://www.gcs.gov.mo/news/detail/en/N20AU30sxL?category=Economy_and_Finance)
- The 2025 visitor release gives the corresponding whole-year counts. [DSEC visitor arrivals for December and the whole year of 2025](https://www.gcs.gov.mo/news/detail/en/N26AWC98hd)
- For 2019 accommodation, the official indicators table gives 90.8% annual occupancy and the revised count of 14,102,425 hotel guests. Use the 2019 column on page 2. [Macao Government Tourism Office, Global Indicators 2019–2020](https://dataplus.macaotourism.gov.mo/document/CHT/Report/GlobalIndicators/2020/1.%20Global%20Indicators%20%202020%20%20Dec.pdf#page=2)
- For 2025 accommodation, the DSEC annual summary gives 89.4% occupancy and 14,559,875 guests. [DSEC Tourism Statistics, 2025](https://www.dsec.gov.mo/getAttachment/6f2ee4a2-c379-47a4-ad95-3dfb6c85caf0/E_TUR_FR_2025_Q4.aspx)

## Reproduce the figures

Download or clone this repository, including its `data` folder. With Python 3.12, open a terminal in the project folder and run the following commands, preferably in a virtual environment.

```sh
python -m pip install -r requirements.txt
python analysis.py
```

The script prints each percentage change and the annual same-day shares, then leaves both figures in `figures/`. All inputs for these two charts are included. Reproducing the team’s full set of monthly and quarterly analyses additionally requires its original data extracts.
