class TableExistsError(Exception):
    """Raised when a table already exists."""
    pass

class TableNotFoundError(Exception):
    """Raised when a table does not exist."""
    pass

class SchemaError(Exception):
    """Raised for invalid schema definitions or bad values."""
    pass

class RowNotFoundError(Exception):
    """Raised when a row is not found."""
    pass

class ConstraintError(Exception):
    """Raised for constraint violations (e.g. updating id)."""
    pass

class IndexError_(Exception):  # avoid clashing with builtin IndexError
    """Raised when index operations fail."""
    pass
