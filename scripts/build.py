"""Build data/national-emissions.csv from EPA's archived national Tier 1 emissions trends workbook."""
import csv, warnings
from pathlib import Path
import openpyxl

warnings.filterwarnings("ignore")
ROOT = Path(__file__).resolve().parent.parent
SHEETS = {"CO": "Carbon monoxide", "NOX": "Nitrogen oxides", "PM10Primary": "PM10 (direct)",
          "PM25Primary": "PM2.5 (direct)", "SO2": "Sulfur dioxide", "VOC": "Volatile organic compounds",
          "NH3": "Ammonia"}
TIER1 = {"FUEL COMB. ELEC. UTIL.": "Fuel combustion: electric utilities", "FUEL COMB. INDUSTRIAL": "Fuel combustion: industrial",
         "FUEL COMB. OTHER": "Fuel combustion: other (incl. homes)", "CHEMICAL & ALLIED PRODUCT MFG": "Chemical and allied product manufacturing",
         "PETROLEUM & RELATED INDUSTRIES": "Petroleum and related industries", "STORAGE & TRANSPORT": "Storage and transport",
         "WASTE DISPOSAL & RECYCLING": "Waste disposal and recycling", "OFF-HIGHWAY": "Off-highway vehicles and engines"}
LABELS = {"Total": "Total", "Wildfires": "Wildfires", "Total without wildfires": "Total excluding wildfires"}

wb = openpyxl.load_workbook(ROOT / "archive/national_tier1_caps_04sep2026.xlsx", data_only=True)
rows = []
for sheet, pollutant in SHEETS.items():
    data = list(wb[sheet].iter_rows(values_only=True))
    hi = next(i for i, r in enumerate(data) if r[0] == "Source Category")
    years = [int(y) for y in data[hi][1:] if y is not None]
    seen = set()
    for r in data[hi + 1:]:
        name = r[0]
        if not name:
            continue
        name = name.strip()
        if name.isupper():  # Tier 1 source categories are in capitals
            category = TIER1.get(name, name.capitalize())
        elif name in LABELS:
            category = LABELS[name]
        else:
            continue  # derived subtotals (miscellaneous without wildfires, sector groups)
        if category in seen:
            break  # the sheet repeats Total in a second, sector-level block
        seen.add(category)
        for y, v in zip(years, r[1:]):
            if v is None or (isinstance(v, str) and v.strip() == "NA"):
                continue
            rows.append({"pollutant": pollutant, "source": category, "year": y, "emissions": round(float(v), 1)})

with open(ROOT / "data/national-emissions.csv", "w", newline="") as f:
    w = csv.DictWriter(f, fieldnames=list(rows[0]), lineterminator="\n")
    w.writeheader(); w.writerows(rows)
print(len(rows), "rows")
