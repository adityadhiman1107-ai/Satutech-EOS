"""
EOS Cache Exceptions
~~~~~~~~~~~~~~~~~~~~

Custom exceptions for the cache infrastructure.
"""

from __future__ import annotations


class CacheError(Exception):
    """
    Base cache exception.
    """


class CacheKeyError(CacheError):
    """
    Raised when a cache key is invalid or not found.
    """


class CacheExpiredError(CacheError):
    """
    Raised when cached data has expired.
    """


class CacheStorageError(CacheError):
    """
    Raised when a cache operation fails.
    """
