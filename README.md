# DemandCast — Demand Forecasting Demo

Predicts approximate product demand using month, promotion, price, temperature, and holiday indicators.

## Structure
- `src/`: reusable model and forecast functions
- `data/`: sample sales dataset
- `models/`: trained model output
- `train.py`: model training script
- `app.py`: Streamlit dashboard

## Run
```bash
python -m venv .venv
# Windows: .venv\Scripts\activate
# macOS/Linux: source .venv/bin/activate
pip install -r requirements.txt
python train.py
streamlit run app.py
```

The included data is intentionally small and synthetic for demonstration. Replace it with verified sales history before drawing business conclusions.
