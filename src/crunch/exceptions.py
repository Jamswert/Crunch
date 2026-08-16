class CrunchError(Exception):
    """Base exception for all crunch-specific errors."""
    pass

class UnsupportedFileTypeError(CrunchError):
    """Raised when a file extention isn't CSV."""
    pass
