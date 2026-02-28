"""
MiniCalculator - Полнофункциональная библиотека для вычислений.

Этот пакет предоставляет набор функций для выполнения
базовых и продвинутых математических операций.
"""

__version__ = '1.0.0'
__author__ = 'Ваше Имя'

from calculator.core import add, subtract, multiply, divide
from calculator.advanced import power, sqrt, factorial

__all__ = ['add', 'subtract', 'multiply', 'divide', 'power', 'sqrt', 'factorial']