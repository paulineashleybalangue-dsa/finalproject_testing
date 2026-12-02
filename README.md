# Healthcare Data Analysis (Philippines)

A reproducible Python workflow for the two supplied datasets. The program processes **raw** CSV files; the cleaned CSV files are retained as reference inputs for validation only.

## Research objectives and visualizations

1. Examine government medical practitioners over time (T9_14): a multi-series line graph for Doctors, Dentists, Nurses, and Midwives, covering 2013–2023.
2. Compare regulated government and private hospitals by region (T9_18): grouped bar charts for each year (2020–2024), separate sector heatmaps for each year, and a latest-year side-by-side heatmap.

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
- PNG visualizations in `outputs/visualizations/`

## Data handling and interpretation notes

- The practitioner table spans 2013–2023; the hospital table spans 2020–2024. The program does not fabricate missing years or interpolate values.
- Hospital type totals are checked against Government + Private.
- Practitioner regional sums are checked against the national total recorded in the raw table.
- Parsed raw values are compared against the supplied cleaned files. Differences are reported; raw values remain the analysis source.
- The regional categories retain the source's labels/ordering conventions in a normalized naming scheme. Verify any official regional boundary/name changes before making longitudinal geographic comparisons.
- The analysis is descriptive. A change during 2020–2024 does not by itself establish that COVID-19 caused the change.
