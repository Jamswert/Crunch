class CrunchError(Exception):
    """Base exception for all crunch-specific errors."""


class UnsupportedFileTypeError(CrunchError):
    """Raised when a file extention isn't CSV."""


class InvalidConditionError(CrunchError):
    """Raised when a condition is invalid."""


class InvalidOperatorError(CrunchError):
    """Raised when an operator is invalid."""


class InvalidOperationError(CrunchError):
    """Raised when an operation is invalid."""


class ColumnNotFoundError(CrunchError):
    """Raised when the column specified isn't found in the data."""
