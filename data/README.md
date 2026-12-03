# Datos

Los datos **no se versionan** en Git (ver `.gitignore`). Esta carpeta documenta su origen.

| Carpeta      | Contenido                                       |
|--------------|-------------------------------------------------|
| `raw/`       | Datos originales, nunca se modifican            |
| `interim/`   | Datos intermedios tras la limpieza              |
| `processed/` | Dataset final listo para entrenar / predecir    |
| `external/`  | Fuentes externas (INE, Ayuntamiento de Sevilla) |

## Diccionario de variables
| Variable      | Tipo       | Descripcion                    |
|---------------|------------|--------------------------------|
| superficie_m2 | numerica   | Superficie en metros cuadrados |
| habitaciones  | numerica   | Numero de habitaciones         |
| banos         | numerica   | Numero de banos                |
| barrio        | categorica | Barrio de Sevilla              |
| planta        | numerica   | Planta de la vivienda          |
| antiguedad    | numerica   | Anos desde la construccion     |
| ascensor      | binaria    | 1 = si, 0 = no                 |
| amueblado     | binaria    | 1 = si, 0 = no                 |
| precio        | objetivo   | Alquiler mensual en EUR        |

## Origen y licencia
Completar: fuente, fecha de descarga y licencia de uso.
Para probar el pipeline: `make sample` genera datos sinteticos en `data/raw/alquileres.csv`.
