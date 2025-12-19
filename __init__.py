# This file initializes the calculator package. It may import and expose key classes or functions from core.py and cli.py.

from .core import Calculator
from .cli import main

__all__ = ['Calculator', 'main']