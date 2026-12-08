from datetime import datetime
from pathlib import Path
from uuid import uuid4

from data_pipeline.core.context import PipelineContext
from data_pipeline.core.pipeline import Pipeline
from data_pipeline.sources.parquet_source import ParquetSource
from data_pipeline.tasks.extract import ExtractTask
from data_pipeline.tasks.transform import TransformTask
from data_pipeline.tasks.load import LoadTask


# Configurações da execução
dataset_name = "yellow_tripdata_2026-08"

run_id = (
    datetime.now().strftime("%Y%m%d_%H%M%S")
    + f"_{uuid4().hex[:8]}"
)

source_url = (
    "https://d37ci6vzurychx.cloudfront.net/"
    "trip-data/yellow_tripdata_2026-08.parquet"
)

filename = f"{dataset_name}.parquet"


# Contexto compartilhado
context = PipelineContext(
    run_id=run_id,
    dataset_name=dataset_name,
)


# Fonte de dados
source = ParquetSource(
    url=source_url,
    filename=filename,
)


# Definição das tarefas
extract_task = ExtractTask(
    source=source,
    stage_root=Path("data/stage"),
    context=context,
)

transform_task = TransformTask(
    context=context,
)

load_task = LoadTask(
    context=context,
    output_path=Path("data/silver") / filename,
)


# Montagem e execução do pipeline
pipeline = Pipeline(
    tasks=[
        extract_task,
        transform_task,
        load_task,
    ]
)

pipeline.run()


# Resultado da execução
print("\nExecução finalizada.")
print(f"Run ID: {context.run_id}")
print(f"Arquivo Stage: {context.stage_path}")
print(f"Arquivo Silver: {load_task.output_path}")