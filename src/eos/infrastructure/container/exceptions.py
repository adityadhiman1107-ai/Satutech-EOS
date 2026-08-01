"""
Custom exceptions for the EOS Service Container.
"""


class ServiceContainerError(Exception):
    """
    Base exception for all service container errors.
    """


class ServiceAlreadyRegisteredError(ServiceContainerError):
    """
    Raised when attempting to register a service that already exists.
    """


class ServiceNotFoundError(ServiceContainerError):
    """
    Raised when a requested service is not registered.
    """
