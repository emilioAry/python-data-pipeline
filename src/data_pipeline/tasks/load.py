from pathlib import Path

from data_pipeline.core.context import PipelineContext
from data_pipeline.core.task import Task
from data_pipeline.utils.exceptions import LoadError
from data_pipeline.utils.decorators import log_execution_time


class LoadTask(Task):
    def __init__(
        self,
        context: PipelineContext,
        output_path: Path,
    ) -> None:
        self.context = context
        self.output_path = Path(output_path)

    @log_execution_time
    def execute(self) -> None:
        try:
            if self.context.dataframe is None:
                raise LoadError(
                    "Não existem dados transformados para carregar."
                )

            if self.context.dataframe.empty:
                raise LoadError(
                    "Não existem registros para carregar na Silver."
                )

            self.output_path.parent.mkdir(
                parents=True,
                exist_ok=True,
            )

            self.context.dataframe.to_parquet(
                self.output_path,
                index=False,
            )

            self.context.logger.info(
                "Data loaded successfully: %s",
                self.output_path,
            )

            self.context.logger.info(
                "Records loaded: %s",
                f"{len(self.context.dataframe):,}",
            )

        except LoadError:
            raise

        except Exception as error:
            raise LoadError(
                "Falha durante a carga dos dados."
            ) from error