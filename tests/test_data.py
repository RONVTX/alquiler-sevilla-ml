import pandas as pd
from src.alquiler_ml.data import clean_data

def test_clean_data_elimina_invalidos():
    df = pd.DataFrame({"superficie_m2": [5, 70, 70], "precio": [500, 800, 800]})
    out = clean_data(df)
    assert len(out) == 1
