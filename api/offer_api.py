import pandas as pd
from fastapi import FastAPI
from fastapi.responses import JSONResponse
from pathlib import Path

app = FastAPI()

# Make path relative to this file
BASE_DIR = Path(__file__).resolve().parent.parent  # Goes to lumen-hack/
CSV_FILE = BASE_DIR / "outputs" / "offer_results.csv"

@app.get("/offer-results")
def get_offer_results():
    if not CSV_FILE.exists():
        return JSONResponse(content={"error": "CSV file not found"}, status_code=404)
    df = pd.read_csv(CSV_FILE)
    return df.to_dict(orient="records")
