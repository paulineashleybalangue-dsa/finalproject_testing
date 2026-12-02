from pathlib import Path
import argparse, json, sys
from src.inspections import inspect_inputs
from src.acquisition import acquire
from src.cleaning import clean_raw_datasets
from src.validation import validate
from src.integration import integrate
from src.analysis import run_analysis
from src.viz import create_visualizations

ROOT = Path(__file__).resolve().parent

def main():
    parser = argparse.ArgumentParser(description="Healthcare data analysis workflow")
    parser.add_argument("--raw-dir", default=str(ROOT/"data/raw"))
    parser.add_argument("--reference-dir", default=str(ROOT/"data/cleaned"))
    parser.add_argument("--output-dir", default=str(ROOT/"outputs"))
    args = parser.parse_args()
    out = Path(args.output_dir)
    for folder in ["cleaned","reports","visualizations","acquired_raw"]:
        (out/folder).mkdir(parents=True,exist_ok=True)

    print("[1/8] Inspecting raw datasets...")
    inspection = inspect_inputs(args.raw_dir)
    (out/"reports"/"inspection_report.json").write_text(json.dumps(inspection,indent=2),encoding="utf-8")
    print("[2/8] Acquiring/preserving raw files...")
    acquire(args.raw_dir,out/"acquired_raw")
    print("[3/8] Cleaning and normalizing raw data...")
    practitioners,hospitals = clean_raw_datasets(args.raw_dir,out/"cleaned")
    print("[4/8] Validating data and comparing with cleaned references...")
    validation = validate(practitioners,hospitals,args.reference_dir,out/"reports")
    print("[5/8] Integrating project summaries...")
    integrate(practitioners,hospitals,out/"reports")
    print("[6/8] Performing descriptive analysis...")
    run_analysis(practitioners,hospitals,out/"reports")
    print("[7/8] Creating visualizations...")
    images=create_visualizations(practitioners,hospitals,out/"visualizations")
    print("[8/8] Workflow complete.")
    print(json.dumps(validation,indent=2))
    print(f"Visualizations created: {len(images)}")
    print(f"Outputs saved in: {out.resolve()}")
    if validation["status"] != "PASS":
        print("WARNING: Review outputs/reports/validation_report.txt before interpreting results.")
        return 1
    return 0

if __name__ == "__main__":
    sys.exit(main())
