# Alquiler Sevilla ML

Modelo de regresion que estima el precio mensual de alquiler de una vivienda en Sevilla capital a partir de sus caracteristicas.

## 1. Que problema resuelve
Ayudar a agencias y propietarios a fijar un precio de alquiler realista y a detectar anuncios sobrevalorados o infravalorados.
Tipo de problema: regresion supervisada (variable objetivo: precio, EUR/mes).

## 2. Datos utilizados
- Anuncios de alquiler (superficie, habitaciones, banos, barrio, planta, antiguedad, ascensor, amueblado).
- Datos abiertos del Ayuntamiento de Sevilla y renta por seccion censal (INE).
- Los datos **no** se incluyen en el repositorio. Ver `data/README.md`.
- Limitaciones: ruido en precios anunciados, valores faltantes, pocos datos en algunos barrios, cambios del mercado.

## 3. Instalacion del entorno
```bash
git https://github.com/RONVTX/alquiler-sevilla-ml.git
cd alquiler-sevilla-ml
python -m venv .venv
source .venv/bin/activate        # Windows: .venv\Scripts\activate
pip install -r requirements.txt
```

## 4. Entrenamiento
1. Colocar el dataset en `data/raw/alquileres.csv` (o generar uno de prueba con `make sample`).
2. Ejecutar:
```bash
python -m src.alquiler_ml.train --config config/params.yaml   # o: make train
```
3. Resultados: modelo en `models/modelo.joblib` y metricas (MAE, RMSE, R2) en `reports/metrics.json`.

## 5. Obtener predicciones
```bash
python -m src.alquiler_ml.predict --model models/modelo.joblib \
    --input data/processed/nuevas_viviendas.csv --output reports/predicciones.csv
```

## 6. Estructura del proyecto
`config/` `data/` `notebooks/` `src/` `models/` `reports/` `tests/` `docs/`

## 7. Colaboracion
Ramas `feature/*`, pull requests con revision. Ver `docs/guia_colaboracion.md`.

## 8. Autoria
Proyecto academico 
