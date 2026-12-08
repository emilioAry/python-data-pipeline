from datetime import datetime
from pathlib import Path
from uuid import uuid4

from data_pipeline.core.pipeline import Pipeline
from data_pipeline.sources.parquet_source import ParquetSource
from data_pipeline.tasks.extract import ExtractTask


run_id = (
    datetime.now().strftime("%Y%m%d_%H%M%S")
    + "_"
    + uuid4().hex[:8]
)

source = ParquetSource(
    url="https://d37ci6vzurychx.cloudfront.net/trip-data/yellow_tripdata_2026-08.parquet",
    filename="yellow_tripdata_2026-08.parquet"
)

extract_task = ExtractTask(
    source=source,
    stage_root=Path("data/stage"),
    dataset_name="yellow_tripdata_2026-08",
    run_id=run_id
)

pipeline = Pipeline(tasks=[extract_task])

pipeline.run()

print(f"Run ID: {run_id}")
print(f"Arquivo gerado: {extract_task.output_path}")