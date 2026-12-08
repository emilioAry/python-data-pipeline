import logging
from dataclasses import dataclass
from pathlib import Path
from typing import Any


@dataclass
class PipelineContext:
    run_id: str
    dataset_name: str
    logger: logging.LoggerAdapter
    stage_path: Path | None = None
    dataframe: Any = None