import math
import os
from contextlib import asynccontextmanager

import mlflow
import pandas as pd
from fastapi import FastAPI, HTTPException
from mlflow import MlflowClient

from api.schemas import MakineVerisi, TahminSonucu


MLFLOW_URI = os.getenv(
    "MLFLOW_TRACKING_URI",
    "http://127.0.0.1:5000"
)

MODEL_ADI = os.getenv(
    "MODEL_ADI",
    "predictive-maintenance-rf"
)

MODEL_ALIAS = os.getenv("MODEL_ALIAS", "champion")

TYPE_KODLARI = {
    "L": 0,
    "M": 1,
    "H": 2
}


@asynccontextmanager
async def lifespan(app: FastAPI):
    mlflow.set_tracking_uri(MLFLOW_URI)

    try:
        model_uri = f"models:/{MODEL_ADI}@{MODEL_ALIAS}"
        app.state.model = mlflow.sklearn.load_model(model_uri)

        client = MlflowClient()
        model_version = client.get_model_version_by_alias(
            MODEL_ADI,
            MODEL_ALIAS
        )

        app.state.model_version = model_version.version
        app.state.feature_names = app.state.model.feature_names_in_

        print(f"Model yüklendi: {MODEL_ADI}")
        print(f"Alias: {MODEL_ALIAS}")
        print(f"Versiyon: {app.state.model_version}")

    except Exception as e:
        raise RuntimeError(f"Model yüklenemedi: {e}") from e

    yield


app = FastAPI(
    title="Predictive Maintenance API",
    description="Makine arızası tahmin servisi",
    version="1.0.0",
    lifespan=lifespan
)


@app.get("/")
def ana_sayfa():
    return {"mesaj": "Predictive Maintenance API çalışıyor."}


@app.get("/health")
def saglik_kontrol():
    return {
        "status": "healthy",
        "model": MODEL_ADI,
        "alias": MODEL_ALIAS,
        "version": app.state.model_version
    }


@app.post("/predict", response_model=TahminSonucu)
def tahmin_yap(veri: MakineVerisi):
    try:
        power_w = (
            veri.torque
            * veri.rotational_speed
            * 2
            * math.pi
            / 60
        )

        temp_diff_k = (
            veri.process_temperature
            - veri.air_temperature
        )

        giris = pd.DataFrame([{
            "type": TYPE_KODLARI[veri.type],
            "air_temperature": veri.air_temperature,
            "process_temperature": veri.process_temperature,
            "rotational_speed": veri.rotational_speed,
            "torque": veri.torque,
            "tool_wear": veri.tool_wear,
            "power_w": power_w,
            "temp_diff_k": temp_diff_k
        }])

        giris = giris[app.state.feature_names]

        tahmin = int(app.state.model.predict(giris)[0])
        olasiliklar = app.state.model.predict_proba(giris)[0]
        ariza_olasiligi = float(olasiliklar[1])

        if tahmin == 1:
            mesaj = "Arıza riski var, bakım planlayın."
        else:
            mesaj = "Makine normal çalışıyor."

        return TahminSonucu(
            ariza_tahmini=tahmin,
            ariza_olasiligi=ariza_olasiligi,
            mesaj=mesaj,
            model_versiyonu=str(app.state.model_version)
        )

    except Exception as e:
        raise HTTPException(
            status_code=500,
            detail=f"Tahmin sırasında hata oluştu: {e}"
        )