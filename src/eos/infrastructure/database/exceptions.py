"""
EOS Database Exceptions
~~~~~~~~~~~~~~~~~~~~~~~

Custom exceptions used by the Database Infrastructure layer.
"""

from __future__ import annotations


class DatabaseError(Exception):
    """
    Base exception for all database-related errors.
    """


class ConnectionError(DatabaseError):
    """
    Raised when a database connection cannot be created or used.
    """


class DatabaseClosedError(DatabaseError):
    """
    Raised when an operation is attempted on a closed database.
    """


class TransactionError(DatabaseError):
    """
    Raised when a database transaction fails.
    """


class QueryExecutionError(DatabaseError):
    """
    Raised when SQL execution fails.
    """


class RecordNotFoundError(DatabaseError):
    """
    Raised when a requested record does not exist.
    """
