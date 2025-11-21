class DataFormatError(Exception):
    """Raised when CSV is missing required columns."""
    pass

class FunctionMappingError(Exception):
    """Raised when test point cannot be mapped to any ideal function."""
    pass