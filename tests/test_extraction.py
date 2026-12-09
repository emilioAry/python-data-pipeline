import logging
from pathlib import Path

from data_pipeline.core.context import PipelineContext
from data_pipeline.tasks.extract import ExtractTask


class FakeSource:
    def extract(self, destination: Path) -> Path:
        destination.mkdir(parents=True, exist_ok=True)

        file_path = destination / "test.parquet"
        file_path.touch()

        return file_path


def test_extraction():
    context = PipelineContext(
        run_id="test_run",
        dataset_name="test_dataset",
        logger=logging.LoggerAdapter(
            logging.getLogger("test_extraction"),
            {"run_id": "test_run"},
        ),
    )

    task = ExtractTask(
        source=FakeSource(),
        stage_root=Path("data/stage"),
        context=context,
    )

    task.execute()

    assert context.stage_path is not None
    assert context.stage_path.exists()
    assert context.stage_path.name == "test.parquet"