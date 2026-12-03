.PHONY: setup sample train predict test

setup:
	python -m venv .venv && . .venv/bin/activate && pip install -r requirements.txt

sample:
	python -m src.alquiler_ml.make_sample_data

train:
	python -m src.alquiler_ml.train --config config/params.yaml

predict:
	python -m src.alquiler_ml.predict --model models/modelo.joblib --input data/processed/nuevas_viviendas.csv --output reports/predicciones.csv

test:
	pytest -q
