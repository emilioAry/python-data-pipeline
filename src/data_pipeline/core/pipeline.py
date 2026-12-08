import logging
from typing import Sequence

from data_pipeline.core.task import Task


class Pipeline:
    def __init__(
        self,
        tasks: Sequence[Task],
        logger: logging.LoggerAdapter,
    ) -> None:

        if not tasks:
            raise ValueError(
                "O pipeline precisa ter pelo menos uma tarefa."
            )

        self.tasks = list(tasks)
        self.logger = logger

    def run(self) -> None:
        self.logger.info("Pipeline started")

        try:
            for task in self.tasks:
                task_name = task.__class__.__name__

                self.logger.info(
                    "Task started: %s",
                    task_name,
                )

                try:
                    task.execute()

                except Exception:
                    self.logger.exception(
                        "Task failed: %s",
                        task_name,
                    )
                    raise

                self.logger.info(
                    "Task completed: %s",
                    task_name,
                )

        except Exception:
            self.logger.error("Pipeline failed")
            raise

        self.logger.info("Pipeline completed successfully")