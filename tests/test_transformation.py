from pathlib import Path

from data_pipeline.tasks.transform import TransformTask


stage_path = Path(
    "data/stage/yellow_tripdata_2026-08/run_id=20261207_223844_b033b534/yellow_tripdata_2026-08.parquet"
)

silver_path = Path(
    "data/silver/yellow_tripdata_2026-08.parquet"
)

transform_task = TransformTask(
    input_path=stage_path,
    output_path=silver_path
)

transform_task.execute()

print(f"Silver existe: {silver_path.exists()}")