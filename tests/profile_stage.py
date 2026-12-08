from pathlib import Path

import pandas as pd


stage_path = Path("data/stage")
files = sorted(stage_path.rglob("*.parquet"))

if not files:
    raise FileNotFoundError("Nenhum arquivo encontrado no Stage.")

file_path = files[-1]
df = pd.read_parquet(file_path)

print("\n=== VALORES DISTINTOS ===")

columns = [
    "VendorID",
    "passenger_count",
    "RatecodeID",
    "store_and_fwd_flag",
    "payment_type",
    "request_source"
]

for column in columns:
    print(f"\n{column}:")
    print(df[column].value_counts(dropna=False).head(20))


print("\n=== VALIDAÇÕES ===")

checks = {
    "Datas de desembarque anteriores ao embarque":
        df["tpep_dropoff_datetime"] < df["tpep_pickup_datetime"],

    "Duração igual a zero":
        df["tpep_dropoff_datetime"] == df["tpep_pickup_datetime"],

    "Distância negativa":
        df["trip_distance"] < 0,

    "Distância igual a zero":
        df["trip_distance"] == 0,

    "Valor total negativo":
        df["total_amount"] < 0,

    "Valor total igual a zero":
        df["total_amount"] == 0,

    "Registros duplicados":
        df.duplicated()
}

for description, condition in checks.items():
    print(f"{description}: {condition.sum():,}")


print("\n=== RESUMO NUMÉRICO ===")

print(
    df[
        [
            "passenger_count",
            "trip_distance",
            "fare_amount",
            "total_amount"
        ]
    ].describe().round(2)
)