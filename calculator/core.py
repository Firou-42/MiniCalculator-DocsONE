"""
Базовые арифметические операции.

Этот модуль содержит функции для выполнения основных
математических операций: сложение, вычитание, умножение, деление.
"""


def add(a, b):
    """
    Складывает два числа.

    :param a: Первое число (int или float)
    :type a: int or float
    :param b: Второе число (int или float)
    :type b: int or float
    :return: Сумма чисел a и b
    :rtype: int or float

    :raises TypeError: Если аргументы не являются числами

    Примеры использования:

    >>> add(2, 3)
    5
    >>> add(-1, 1)
    0
    >>> add(2.5, 3.1)
    5.6
    >>> add(0, 0)
    0
    """
    if not isinstance(a, (int, float)) or not isinstance(b, (int, float)):
        raise TypeError("Оба аргумента должны быть числами")
    return a + b


def subtract(a, b):
    """
    Вычитает второе число из первого.

    :param a: Уменьшаемое (int или float)
    :type a: int or float
    :param b: Вычитаемое (int или float)
    :type b: int or float
    :return: Разность чисел a и b
    :rtype: int or float

    :raises TypeError: Если аргументы не являются числами

    Примеры использования:

    >>> subtract(5, 3)
    2
    >>> subtract(10, 7)
    3
    >>> subtract(2.5, 1.5)
    1.0
    >>> subtract(0, 5)
    -5
    """
    if not isinstance(a, (int, float)) or not isinstance(b, (int, float)):
        raise TypeError("Оба аргумента должны быть числами")
    return a - b


def multiply(a, b):
    """
    Умножает два числа.

    :param a: Первый множитель (int или float)
    :type a: int or float
    :param b: Второй множитель (int или float)
    :type b: int or float
    :return: Произведение чисел a и b
    :rtype: int or float

    :raises TypeError: Если аргументы не являются числами

    Примеры использования:

    >>> multiply(3, 4)
    12
    >>> multiply(-2, 5)
    -10
    >>> multiply(2.5, 4)
    10.0
    >>> multiply(0, 100)
    0
    """
    if not isinstance(a, (int, float)) or not isinstance(b, (int, float)):
        raise TypeError("Оба аргумента должны быть числами")
    return a * b


def divide(a, b):
    """
    Делит первое число на второе.

    :param a: Делимое (int или float)
    :type a: int or float
    :param b: Делитель (int или float)
    :type b: int or float
    :return: Частное от деления a на b
    :rtype: float

    :raises TypeError: Если аргументы не являются числами
    :raises ZeroDivisionError: Если делитель равен нулю

    Примеры использования:

    >>> divide(10, 2)
    5.0
    >>> divide(7, 2)
    3.5
    >>> divide(5.0, 2.0)
    2.5
    >>> divide(0, 5)
    0.0

    >>> divide(10, 0)
    Traceback (most recent call last):
        ...
    ZeroDivisionError: Деление на ноль запрещено
    """
    if not isinstance(a, (int, float)) or not isinstance(b, (int, float)):
        raise TypeError("Оба аргумента должны быть числами")
    if b == 0:
        raise ZeroDivisionError("Деление на ноль запрещено")
    return a / b