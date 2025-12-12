"""
Validator - A Simple Data Validation Library

Provides utilities for validating data with customizable rules.
"""

__version__ = "0.1.0"

from .core import (
    Validator,
    ValidationError,
    required,
    email,
    min_length
)

__all__ = [
    'Validator',
    'ValidationError',
    'required',
    'email',
    'min_length'
]

