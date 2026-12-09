from pathlib import Path

from data_pipeline.core.context import PipelineContext
from data_pipeline.core.task import Task
from data_pipeline.sources.base import DataSource
from data_pipeline.utils.exceptions import ExtractionError
from data_pipeline.utils.decorators import log_execution_time


class ExtractTask(Task):
    def __init__(
        self,
        source: DataSource,
        stage_root: Path,
        context: PipelineContext,
    ) -> None:
        self.source = source
        self.stage_root = Path(stage_root)
        self.context = context

    @log_execution_time
    def execute(self) -> None:
        destination = (
            self.stage_root
            / self.context.dataset_name
            / f"run_id={self.context.run_id}"
        )

        try:
            self.context.stage_path = self.source.extract(
                destination
            )

            self.context.logger.info(
                "Extracted file: %s",
                self.context.stage_path,
            )

        except ExtractionError:
            raise

        except Exception as error:
            raise ExtractionError(
                "Falha durante a tarefa de extração."
            ) from error