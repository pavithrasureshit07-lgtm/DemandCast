from pathlib import Path
from src.model import train_model

ROOT = Path(__file__).resolve().parent
(ROOT / "models").mkdir(exist_ok=True)
train_model(ROOT / "data/sales_sample.csv", ROOT / "models/demand_model.joblib")
print("DemandCast model trained and saved.")
