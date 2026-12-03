"""Prediccion. Uso: python -m src.alquiler_ml.predict --model ... --input ... --output ..."""
import argparse
from pathlib import Path
import joblib, pandas as pd
from .features import NUMERICAS, CATEGORICAS

def main(model_path, input_path, output_path):
    model = joblib.load(model_path)
    df = pd.read_csv(input_path)
    df["precio_estimado"] = model.predict(df[NUMERICAS + CATEGORICAS]).round(0)
    Path(output_path).parent.mkdir(parents=True, exist_ok=True)
    df.to_csv(output_path, index=False)
    print(f"Predicciones guardadas en {output_path}")

if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--model", default="models/modelo.joblib")
    ap.add_argument("--input", required=True)
    ap.add_argument("--output", default="reports/predicciones.csv")
    a = ap.parse_args()
    main(a.model, a.input, a.output)
