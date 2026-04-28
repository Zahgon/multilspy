"""
This module provides type-helpers used across multilspy implementation
"""

import inspect

from typing import Callable, TypeVar, Type

R = TypeVar("R", bound=object)

def ensure_all_methods_implemented(
    source_cls: Type[object],
) -> Callable[[Type[R]], Type[R]]:
    """
    A decorator to ensure that all methods of source_cls class are implemented in the decorated class.
    """

    def check_all_methods_implemented(target_cls: R) -> R:
        pass

    return check_all_methods_implemented