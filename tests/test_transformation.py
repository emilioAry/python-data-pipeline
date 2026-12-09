import logging

import pandas as pd

from data_pipeline.core.context import PipelineContext
from data_pipeline.tasks.transform import TransformTask


def test_transformation(tmp_path):
    input_path = tmp_path / "input.parquet"

    df = pd.DataFrame({
        "Passenger_Count": [1, 2, 1],
        "RateCodeID": [1, 1, 1],
        "Tpep_Pickup_Datetime": pd.to_datetime([
            "2026-08-01 10:00:00",
            "2026-08-01 11:00:00",
            "2026-08-01 10:00:00",
        ]),
        "Tpep_Dropoff_Datetime": pd.to_datetime([
            "2026-08-01 10:30:00",
            "2026-08-01 11:45:00",
            "2026-08-01 10:30:00",
        ]),
    })

    df.to_parquet(input_path, index=False)

    context = PipelineContext(
        run_id="test_run",
        dataset_name="test_dataset",
        logger=logging.LoggerAdapter(
            logging.getLogger("test_transformation"),
            {"run_id": "test_run"},
        ),
        stage_path=input_path,
    )

    task = TransformTask(context=context)

    task.execute()

    result = context.dataframe

    assert result is not None
    assert len(result) == 2
    assert "pickup_date" in result.columns
    assert "trip_duration_minutes" in result.columns
    assert result["trip_duration_minutes"].tolist() == [30.0, 45.0]
    assert str(result["passenger_count"].dtype) == "Int64"