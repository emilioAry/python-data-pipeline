from pathlib import Path

from data_pipeline.core.context import PipelineContext
from data_pipeline.core.task import Task
from data_pipeline.sources.base import DataSource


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

    def execute(self) -> None:
        destination = (
            self.stage_root
            / self.context.dataset_name
            / f"run_id={self.context.run_id}"
        )

        self.context.stage_path = self.source.extract(destination)

        print(f"Extração concluída: {self.context.stage_path}")