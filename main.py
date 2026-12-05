import joblib, pandas as pd
from fastapi import FastAPI, Depends
from fastapi.middleware.cors import CORSMiddleware
from sqlalchemy.orm import Session
from database import Base, engine, get_db
import model, schemas

Base.metadata.create_all(bind=engine)   # creates tables on startup
app = FastAPI(title="Water Potability API")
app.add_middleware(CORSMiddleware, allow_origins=["*"], allow_methods=["*"], allow_headers=["*"])

model_ = joblib.load("models/xgb_model.pkl")
FEATURES = ["ph","hardness","solids","chloramines","sulfate",
            "conductivity","organic_carbon","trihalomethanes","turbidity"]

@app.post("/predict", response_model=schemas.PredictionOut)
def predict(data: schemas.WaterInput, db: Session = Depends(get_db)):
    row = data.model_dump()
    X = pd.DataFrame([[row[f] for f in FEATURES]], columns=FEATURES)
    prob = float(model_.predict_proba(X)[0][1])
    potable = prob >= 0.5

    db.add(model.WaterTest(**row, potable=potable, probability=prob))
    db.commit()
    return {"potable": potable, "probability": round(prob, 3)}

@app.get("/history", response_model=list[schemas.TestRecord])
def history(limit: int = 50, db: Session = Depends(get_db)):
    return db.query(model.WaterTest).order_by(model.WaterTest.id.desc()).limit(limit).all()