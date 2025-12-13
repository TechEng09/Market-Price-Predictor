from fastapi import FastAPI, APIRouter, HTTPException
from pydantic import BaseModel
from catboost import CatBoostRegressor
import pandas as pd
from datetime import datetime
import uvicorn

# ============================
# 1️⃣ Request & Response Models
# ============================

class PriceRequest(BaseModel):
    market: str
    commodity: str
    state : str

class PredictionResponse(BaseModel):
    predicted_price_ngn_per_kg: float

# ============================
# 2️⃣ Load trained model
# ============================

model = CatBoostRegressor()
try:
    model.load_model("market_price_predictor.cbm")
except Exception as e:
    raise RuntimeError(f"Error loading model: {e}")

# ============================
# 3️⃣ Initialize FastAPI
# ============================

app = FastAPI(
    title="Commodity Price Prediction API",
    description="Predict prices of commodities in NGN/kg using current date automatically",
    version="1.1"
)

router = APIRouter(prefix="/api/market_price/v1")

# ============================
# 4️⃣ Helper function
# ============================

def get_season(month: int) -> str:
    """Return 'dry' or 'rainy' depending on month"""
    return "dry" if month in [11, 12, 1, 2, 3] else "rainy"

def prepare_input_data(market: str, commodity: str, state : str) -> pd.DataFrame:
    """Prepare a single-row DataFrame for prediction"""
    today = datetime.today()
    return pd.DataFrame([{
        "market": market,
        "commodity": commodity,
        "state" : state,
        "year": today.year,
        "month": today.month,
        "day": today.timetuple().tm_yday,
        "season": get_season(today.month),
        # Lag & rolling features, placeholder 0
        "price_lag_1": 0,
        "price_lag_7": 0,
        "price_lag_30": 0,
        "roll_7": 0,
        "roll_30": 0
    }])

# ============================
# 5️⃣ Prediction Endpoint
@router.post("/predict", response_model=PredictionResponse)
def predict_price(payload: PriceRequest):
    try:
        df = prepare_input_data(payload.market, payload.commodity, payload.state)
        pred = model.predict(df)[0]
        return {"predicted_price_ngn_per_kg": round(pred, 2)}
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Prediction failed: {str(e)}")

# ============================
# 6️⃣ Include router
# ============================

app.include_router(router)

# ============================
# 7️⃣ Run Uvicorn
# ============================

if __name__ == "__main__":
    uvicorn.run("main:app", host="0.0.0.0", port=8000, reload=True)
