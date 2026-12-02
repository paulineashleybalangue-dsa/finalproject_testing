# Healthcare Data Analysis (Philippines)

A reproducible Python workflow for the two supplied datasets. The program processes **raw** CSV files; the cleaned CSV files are retained as reference inputs for validation only.

## Research objectives and exactly four visualizations

The workflow creates **exactly four PNG visualizations**: two for T9_14 and two for T9_18. It removes older PNGs in the visualization output folder before creating the four current figures, preventing stale extra charts from remaining after reruns.

1. **T9_14 — Line graph:** government medical practitioners by category (Doctors, Dentists, Nurses, and Midwives), with all available years from 2013–2023 on the x-axis.
2. **T9_18 — Grouped bar graph:** nationwide regulated hospital totals by year (2020–2024), with Government and Private bars side by side for each year.
3. **T9_18 — Regional heatmap:** all regions as rows and ten columns representing Government and Private hospitals for each year from 2020–2024. Cell labels show the exact counts.

The source measures *government* medical practitioners only. It does not provide private-sector practitioner counts. The hospital data does distinguish Government and Private. Do not interpret the two tables as a matched practitioner-to-hospital staffing ratio.

## Project structure

```text
Healthcare_Data_Analysis/
├── data/
│   ├── raw/                 # Original supplied CSV files; workflow reads these
│   └── cleaned/             # Supplied cleaned files; validation reference only
├── outputs/
│   ├── acquired_raw/
│   ├── cleaned/
│   ├── reports/
│   └── visualizations/
├── src/
│   ├── inspections.py
│   ├── acquisition.py
│   ├── cleaning.py
│   ├── validation.py
│   ├── integration.py
│   ├── analysis.py
│   └── viz.py
├── tests/test_workflow.py
├── main.py
└── requirements.txt
```

## Setup

Python 3.9+ is recommended.

```bash
python -m venv .venv
# Windows:
.venv\Scripts\activate
# macOS/Linux:
source .venv/bin/activate

pip install -r requirements.txt
```

## Run the complete workflow

From the project root:

```bash
python main.py
```

Optional custom directories:

```bash
python main.py --raw-dir data/raw --reference-dir data/cleaned --output-dir outputs
```

## Run tests

```bash
python -m unittest discover -s tests -v
```

## Outputs

- `outputs/cleaned/medical_practitioners_long.csv`
- `outputs/cleaned/regulated_hospitals_long.csv`
- normalized wide-format copies
- `outputs/reports/validation_report.txt`
- practitioner and hospital summary/statistics CSV files
- Exactly four PNG visualizations in `outputs/visualizations/` (practitioner line graph and regional heatmap; hospital sector bar graph and regional hospital heatmap)

## Data handling and interpretation notes

- The practitioner table spans 2013–2023; the hospital table spans 2020–2024. The program does not fabricate missing years or interpolate values.
- Hospital type totals are checked against Government + Private.
- Practitioner regional sums are checked against the national total recorded in the raw table.
- Parsed raw values are compared against the supplied cleaned files. Differences are reported; raw values remain the analysis source.
- The regional categories retain the source's labels/ordering conventions in a normalized naming scheme. Verify any official regional boundary/name changes before making longitudinal geographic comparisons.
- The analysis is descriptive. A change during 2020–2024 does not by itself establish that COVID-19 caused the change.
