import logging
from pathlib import Path


def configure_logger(
    run_id: str,
    log_dir: Path = Path("logs"),
) -> logging.LoggerAdapter:

    log_dir = Path(log_dir)
    log_dir.mkdir(parents=True, exist_ok=True)

    logger = logging.getLogger(f"data_pipeline.{run_id}")
    logger.setLevel(logging.INFO)
    logger.propagate = False

    # Evita duplicação de handlers caso o logger seja configurado novamente
    for handler in logger.handlers[:]:
        logger.removeHandler(handler)
        handler.close()

    log_file = log_dir / f"pipeline_{run_id}.log"

    formatter = logging.Formatter(
        fmt=(
            "%(asctime)s | %(levelname)s | "
            "run_id=%(run_id)s | %(message)s"
        ),
        datefmt="%Y-%m-%d %H:%M:%S",
    )

    file_handler = logging.FileHandler(
        log_file,
        encoding="utf-8",
    )
    file_handler.setFormatter(formatter)

    console_handler = logging.StreamHandler()
    console_handler.setFormatter(formatter)

    logger.addHandler(file_handler)
    logger.addHandler(console_handler)

    return logging.LoggerAdapter(
        logger,
        {"run_id": run_id},
    )