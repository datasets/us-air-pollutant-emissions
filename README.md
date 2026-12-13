US sulfur dioxide emissions have fallen 95% since 1970 and nitrogen oxides 71%, but wildfires now swing the national total for fine particles: in 2022 they emitted 2.8 million tons, 38% of the US total and three times as much as power plants, factories, vehicles and engines combined. National emissions of seven air pollutants by source, 1970–2025, from the US Environmental Protection Agency.

This is a frozen snapshot of EPA's emissions trends workbook updated on 4 September 2026, retrieved on 13 December 2026.

## What stands out

From 1970 to 2025 US emissions of sulfur dioxide fell 95%, carbon monoxide 76%, nitrogen oxides 71% and volatile organic compounds 61%. Nitrogen oxides from highway vehicles fell from 12.6 million tons to 2 million.

Fine particles are different. Direct PM2.5 emissions from power plants, factories, vehicles and engines have fallen, but wildfire emissions have grown. From 2002 to 2014 wildfires emitted about 460,000 tons of PM2.5 a year; in 2020, 2021 and 2022 they emitted 1.7, 2.4 and 2.8 million tons. In 2022 that was 38% of all direct PM2.5 emissions in the US, three times the 900,000 tons from power plants, factories, petroleum and chemical plants, vehicles and engines combined.

## Data

### data/national-emissions.csv

One row per pollutant, source and year (4,240 rows).

- `pollutant`: Carbon monoxide, Nitrogen oxides, Sulfur dioxide, Volatile organic compounds, PM10 (direct), PM2.5 (direct) or Ammonia. "Direct" particles are emitted as particles; particles that form later in the air from sulfur dioxide, nitrogen oxides and ammonia are not included.
- `source`: one of EPA's 13 Tier 1 source categories (Fuel combustion: electric utilities, Fuel combustion: industrial, Fuel combustion: other (incl. homes), Chemical and allied product manufacturing, Metals processing, Petroleum and related industries, Other industrial processes, Solvent utilization, Storage and transport, Waste disposal and recycling, Highway vehicles, Off-highway vehicles and engines, Miscellaneous), or `Total`, `Wildfires` and `Total excluding wildfires`. Wildfires are part of Miscellaneous, which also includes prescribed fires, agriculture, dust and other sources; the Tier 1 categories add up to Total.
- `year`: 1970, 1975, 1980, 1985 and every year from 1990 to 2025. PM2.5 and ammonia start in 1990. Wildfires are separated from 1970 for carbon monoxide and volatile organic compounds, from 1990 for nitrogen oxides and sulfur dioxide, and from 2002 for particles and ammonia.
- `emissions`: thousands of short tons (1 short ton = 2,000 lb, about 0.91 tonnes), rounded to one decimal place.

Source names are written out in plain words (EPA's workbook abbreviates them, e.g. "FUEL COMB. ELEC. UTIL."). Values are EPA's, rounded to one decimal place, so categories may not sum exactly to Total.

## How to read it

- **Estimates, not measurements.** EPA builds them from activity data, emission factors and measured emissions from power plants; methods change over time. EPA re-estimated 2002–2019 with a consistent method in 2023, so the series is smoothest from 2002.
- **The latest years are partly carried forward.** EPA's notes say 2024 and 2025 repeat the 2023 National Emissions Inventory except for power-plant nitrogen oxides and sulfur dioxide and draft wildfire (and, for 2024, prescribed fire) estimates. Year-to-year changes since 2023 in other sources are not real changes.
- **Emissions are not concentrations.** For what people breathe, see core/us-air-quality-trends; for smoke at county level, core/us-wildfire-smoke-pm25.
- **No wildfire figures for nitrogen oxides and sulfur dioxide before 1990.** EPA's workbook still gives a "Total excluding wildfires" for 1970–1985, which differs from Total by up to 1 thousand tons; do not subtract the two to estimate early wildfire emissions.
- Biogenic emissions (from plants and soils) are not included. Lead is not in this workbook.

## Source and licence

US Environmental Protection Agency, Air Pollutant Emissions Trends Data, national Tier 1 criteria air pollutant emissions (`national_tier1_caps_04sep2026.xlsx`, updated 4 September 2026): https://www.epa.gov/air-emissions-inventories/air-pollutant-emissions-trends-data.

These EPA-produced data are in the public domain in the United States (https://edg.epa.gov/EPA_Data_License.html); EPA asks for acknowledgement. Please credit: US EPA, Air Pollutant Emissions Trends Data. The original workbook, its checksum and the build script are in the repository (`archive/`, `scripts/build.py`).

## Upkeep

Frozen snapshot, retrieved 13 December 2026. EPA updates the workbook about once a year. To refresh, download the new national Tier 1 workbook, change its file name in `scripts/build.py`, run `python3 scripts/build.py` (needs openpyxl) and update the figures quoted here.
