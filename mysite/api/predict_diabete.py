import os
import joblib
from fastapi import APIRouter
from mysite.database.schema import DiabeteSchema

BASE_DIR = os.path.dirname(os.path.abspath(__file__))

model_path = os.path.join(BASE_DIR, '../ml_models/model (3).pkl')
scaler_path = os.path.join(BASE_DIR, '../ml_models/scaled (1).pkl')

model = joblib.load(model_path)
scaled = joblib.load(scaler_path)

predict_router = APIRouter(prefix='/predict', tags=['Diabetes'])


@predict_router.post('/')
async def predict_diabete(diabete: DiabeteSchema):
    try:
        data = list(diabete.dict().values())
        scaled_data = scaled.transform([data])
        pred = model.predict(scaled_data)[0]
        return {"Diabete": int(pred)}
    except Exception as e:
        return {"error": str(e)}