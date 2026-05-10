from pathlib import Path

ROOT_DIR = Path(__file__).resolve().parents[1]
DATA_DIR = ROOT_DIR / "data"
REPORTS_DIR = ROOT_DIR / "reports"
FIGURES_DIR = REPORTS_DIR / "figures"

DATA_PATH = DATA_DIR / "manufacturing_quality_data.csv"
REPORT_PATH = REPORTS_DIR / "quality_report.md"
METRICS_PATH = REPORTS_DIR / "metrics.json"

TARGET_DIMENSION = 50.0
LSL = 49.5
USL = 50.5
RANDOM_SEED = 42
N_RECORDS = 5000
