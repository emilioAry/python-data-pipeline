from typing import Sequence

from data_pipeline.core.task import Task


class Pipeline:

    def __init__(self, tasks: Sequence[Task]) -> None:

        if not tasks:
            raise ValueError("O pipeline precisa ter pelo menos uma tarefa.")

        self.tasks = list(tasks)

    def run(self) -> None:

        for task in self.tasks:
            task.execute()