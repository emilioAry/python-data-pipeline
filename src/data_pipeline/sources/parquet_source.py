from pathlib import Path

import requests

from data_pipeline.sources.base import DataSource
from data_pipeline.utils.exceptions import ExtractionError


class ParquetSource(DataSource):
    def __init__(self, url: str, filename: str):
        self.url = url
        self.filename = filename

    def extract(self, destination: Path) -> Path:
        destination = Path(destination)
        destination.mkdir(parents=True, exist_ok=True)

        file_path = destination / self.filename
        temp_path = file_path.with_suffix(
            file_path.suffix + ".part"
        )

        if file_path.exists():
            raise ExtractionError(
                f"O arquivo já existe: {file_path}"
            )

        try:
            with requests.get(
                self.url,
                stream=True,
                timeout=(10, 120),
            ) as response:

                response.raise_for_status()

                total_bytes = 0

                with open(temp_path, "wb") as file:
                    for chunk in response.iter_content(
                        chunk_size=1024 * 1024
                    ):
                        if chunk:
                            file.write(chunk)
                            total_bytes += len(chunk)

            if total_bytes == 0:
                raise ExtractionError(
                    "O arquivo recebido está vazio."
                )

            temp_path.replace(file_path)

            return file_path

        except ExtractionError:
            temp_path.unlink(missing_ok=True)
            raise

        except (requests.RequestException, OSError) as error:
            temp_path.unlink(missing_ok=True)

            raise ExtractionError(
                f"Falha na extração do arquivo {self.filename}."
            ) from error