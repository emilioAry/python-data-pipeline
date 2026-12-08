class PipelineError(Exception):
    """Exceção-base do pipeline."""


class ExtractionError(PipelineError):
    """Erro durante a extração dos dados."""


class TransformationError(PipelineError):
    """Erro durante a transformação dos dados."""


class LoadError(PipelineError):
    """Erro durante a carga dos dados."""