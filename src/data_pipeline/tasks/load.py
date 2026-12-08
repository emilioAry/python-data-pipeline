from pathlib import Path

from data_pipeline.core.context import PipelineContext
from data_pipeline.core.task import Task


class LoadTask(Task):
    def __init__(
        self,
        context: PipelineContext,
        output_path: Path,
    ) -> None:
        self.context = context
        self.output_path = Path(output_path)

    def execute(self) -> None:
        if self.context.dataframe is None:
            raise RuntimeError(
                "Não existem dados transformados para carregar."
            )

        if self.context.dataframe.empty:
            raise ValueError(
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

        print(f"Carga concluída: {self.output_path}")
        print(
            f"Registros carregados: "
            f"{len(self.context.dataframe):,}"
        )