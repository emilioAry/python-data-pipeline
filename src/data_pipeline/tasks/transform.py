import pandas as pd

from data_pipeline.core.context import PipelineContext
from data_pipeline.core.task import Task
from data_pipeline.utils.exceptions import TransformationError
from data_pipeline.utils.decorators import log_execution_time


class TransformTask(Task):
    def __init__(self, context: PipelineContext) -> None:
        self.context = context

    @log_execution_time
    def execute(self) -> None:
        try:
            if self.context.stage_path is None:
                raise TransformationError(
                    "O caminho do arquivo Stage não foi definido."
                )

            df = pd.read_parquet(self.context.stage_path)

            # Padronização dos nomes das colunas
            df.columns = df.columns.str.strip().str.lower()

            # Conversão para tipos inteiros que permitem valores nulos
            df["passenger_count"] = (
                df["passenger_count"].astype("Int64")
            )

            df["ratecodeid"] = (
                df["ratecodeid"].astype("Int64")
            )

            # Remoção de duplicidades exatas
            df = df.drop_duplicates()

            # Criação de atributos derivados
            df["pickup_date"] = (
                df["tpep_pickup_datetime"].dt.date
            )

            df["trip_duration_minutes"] = (
                (
                    df["tpep_dropoff_datetime"]
                    - df["tpep_pickup_datetime"]
                )
                .dt.total_seconds()
                / 60
            ).round(2)

            self.context.dataframe = df

            self.context.logger.info("Transformation completed")
            self.context.logger.info(
                "Records processed: %s",
                f"{len(df):,}",
            )

        except TransformationError:
            raise

        except Exception as error:
            raise TransformationError(
                "Falha durante a transformação dos dados."
            ) from error