"""Carga y limpieza de datos."""
import pandas as pd

def load_data(path):
    return pd.read_csv(path)

def clean_data(df):
    """Elimina duplicados, precios/superficies invalidos y filas sin objetivo."""
    df = df.drop_duplicates().dropna(subset=["precio"])
    df = df[(df["superficie_m2"] > 10) & (df["precio"] > 0)]
    return df.reset_index(drop=True)
