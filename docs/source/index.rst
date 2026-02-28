Welcome to MiniCalculator's documentation!
==========================================

.. toctree::
   :maxdepth: 2
   :caption: Contents:

   api_reference
   changelog

Overview
========

**MiniCalculator** - это полнофункциональная библиотека для выполнения
математических вычислений с полной тестовой базой и документацией.

Возможности библиотеки:
-----------------------

* **Базовые операции**: сложение, вычитание, умножение, деление
* **Продвинутые функции**: возведение в степень, квадратный корень, факториал
* **Полное тестирование**: интеграция с pytest и doctest
* **Отчеты о покрытии**: генерация отчетов coverage
* **Подробная документация**: автогенерация через Sphinx

Quick Start
-----------

.. code-block:: python

   from calculator.core import add, subtract, multiply, divide
   from calculator.advanced import power, sqrt, factorial

   # Базовые операции
   result = add(5, 3)
   print(result)  # 8

   # Продвинутые вычисления
   result = power(2, 10)
   print(result)  # 1024

   result = factorial(5)
   print(result)  # 120

Modules
-------

.. autosummary::
   :toctree: generated

   calculator.core
   calculator.advanced

Testing & Coverage
------------------

Библиотека включает:

* Модульные тесты с использованием **pytest**
* Doctest примеры в docstrings
* Отчеты о покрытии кода
* Интеграцию тестов в документацию

Indices and tables
==================

* :ref:`genindex`
* :ref:`modindex`
* :ref:`search`
