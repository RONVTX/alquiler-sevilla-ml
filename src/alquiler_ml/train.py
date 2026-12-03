"""Entrenamiento. Uso: python -m src.alquiler_ml.train --config config/params.yaml"""
import argparse, json
from pathlib import Path
import joblib, yaml
from sklearn.ensemble import RandomForestRegressor
from sklearn.model_selection import train_test_split
from sklearn.pipeline import Pipeline
from .data import load_data, clean_data
from .features import build_preprocessor, NUMERICAS, CATEGORICAS
from .evaluate import regression_metrics

def main(config_path):
    cfg = yaml.safe_load(open(config_path))
    df = clean_data(load_data(cfg["paths"]["raw_data"]))
    X, y = df[NUMERICAS + CATEGORICAS], df[cfg["target"]]
    X_tr, X_te, y_tr, y_te = train_test_split(X, y, test_size=cfg["test_size"], random_state=cfg["seed"])
    model = Pipeline([("prep", build_preprocessor()),
                      ("rf", RandomForestRegressor(random_state=cfg["seed"], **cfg["model"]))])
    model.fit(X_tr, y_tr)
    metrics = regression_metrics(y_te, model.predict(X_te))
    Path(cfg["paths"]["model"]).parent.mkdir(parents=True, exist_ok=True)
    joblib.dump(model, cfg["paths"]["model"])
    Path(cfg["paths"]["metrics"]).parent.mkdir(parents=True, exist_ok=True)
    json.dump(metrics, open(cfg["paths"]["metrics"], "w"), indent=2)
    print("Modelo guardado. Metricas:", metrics)

if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--config", default="config/params.yaml")
    main(ap.parse_args().config)
