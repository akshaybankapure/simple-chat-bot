"""Step 10: Complete custom exception classes."""


class BaseAPIException(Exception):
    """Base exception for API errors."""

    def __init__(self, message: str, status_code: int = 500):
        self.message = message
        self.status_code = status_code
        super().__init__(self.message)


class OllamaConnectionError(BaseAPIException):
    """Raised when Ollama connection fails."""

    def __init__(self, message: str = "Failed to connect to Ollama"):
        super().__init__(message, status_code=503)


class OllamaModelError(BaseAPIException):
    """Raised when Ollama model operation fails."""

    def __init__(self, message: str = "Ollama model operation failed"):
        super().__init__(message, status_code=500)


class ETLProcessingError(BaseAPIException):
    """Raised when ETL processing fails."""

    def __init__(self, message: str = "ETL processing failed"):
        super().__init__(message, status_code=500)


class FileValidationError(BaseAPIException):
    """Raised when file validation fails."""

    def __init__(self, message: str = "File validation failed"):
        super().__init__(message, status_code=400)

