from fastapi import status


class AppError(Exception):
    def __init__(self, detail: str, status_code: int) -> None:
        self.detail = detail
        self.status_code = status_code
        super().__init__(detail)


class NotFoundError(AppError):
    def __init__(self, detail: str = "Resource not found") -> None:
        super().__init__(detail=detail, status_code=status.HTTP_404_NOT_FOUND)


class ConflictError(AppError):
    def __init__(self, detail: str = "Conflict with existing resource") -> None:
        super().__init__(detail=detail, status_code=status.HTTP_409_CONFLICT)


class DomainValidationError(AppError):
    def __init__(self, detail: str = "Invalid data") -> None:
        super().__init__(
            detail=detail, status_code=status.HTTP_422_UNPROCESSABLE_ENTITY
        )


class ExternalServiceError(AppError):
    def __init__(self, detail: str = "External service error") -> None:
        super().__init__(detail=detail, status_code=status.HTTP_502_BAD_GATEWAY)