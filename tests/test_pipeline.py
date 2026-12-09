import logging

from data_pipeline.core.pipeline import Pipeline


class FakeTask:
    def __init__(self, name, execution_order):
        self.name = name
        self.execution_order = execution_order

    def execute(self):
        self.execution_order.append(self.name)


def test_pipeline_execution():
    execution_order = []

    tasks = [
        FakeTask("extract", execution_order),
        FakeTask("transform", execution_order),
        FakeTask("load", execution_order),
    ]

    logger = logging.getLogger("test_pipeline")

    pipeline = Pipeline(
        tasks=tasks,
        logger=logger,
    )

    pipeline.run()

    assert execution_order == [
        "extract",
        "transform",
        "load",
    ]