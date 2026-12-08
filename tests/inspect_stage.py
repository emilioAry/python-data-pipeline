from pathlib import Path

import pandas as pd


stage_path = Path("data/stage")

files = list(stage_path.rglob("*.parquet"))

if not files:
    raise FileNotFoundError("Nenhum arquivo Parquet encontrado no Stage.")

file_path = files[-1]

df = pd.read_parquet(file_path)

print(f"Arquivo: {file_path}")
print(f"Registros: {len(df):,}")
print(f"Colunas: {len(df.columns)}")

print("\nTipos de dados:")
print(df.dtypes)

print("\nPrimeiros registros:")
print(df.head())

print("\nValores nulos:")
print(df.isnull().sum())