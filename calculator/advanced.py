"""
Продвинутые математические операции.

Этот модуль содержит функции для выполнения более сложных
математических вычислений: возведение в степень, извлечение
квадратного корня, факториал.
"""


def power(base, exp):
    """
    Возводит число в степень.

    :param base: Основание степени (int или float)
    :type base: int or float
    :param exp: Показатель степени (int или float)
    :type exp: int or float
    :return: Результат возведения base в степень exp
    :rtype: float

    :raises TypeError: Если аргументы не являются числами
    :raises ValueError: Если основание отрицательное, а показатель дробный

    Примеры использования:

    >>> power(2, 3)
    8
    >>> power(5, 0)
    1
    >>> power(2, -1)
    0.5
    >>> power(4, 0.5)
    2.0
    """
    if not isinstance(base, (int, float)) or not isinstance(exp, (int, float)):
        raise TypeError("Оба аргумента должны быть числами")
    if base < 0 and isinstance(exp, float) and not exp.is_integer():
        raise ValueError("Отрицательное число нельзя возвести в дробную степень")
    return base ** exp


def sqrt(value):
    """
    Извлекает квадратный корень из числа.

    :param value: Число, из которого извлекается корень (int или float)
    :type value: int or float
    :return: Квадратный корень из value
    :rtype: float

    :raises TypeError: Если аргумент не является числом
    :raises ValueError: Если число отрицательное

    Примеры использования:

    >>> sqrt(4)
    2.0
    >>> sqrt(9)
    3.0
    >>> sqrt(2.25)
    1.5
    >>> sqrt(0)
    0.0

    >>> sqrt(-1)
    Traceback (most recent call last):
        ...
    ValueError: Нельзя извлечь квадратный корень из отрицательного числа
    """
    if not isinstance(value, (int, float)):
        raise TypeError("Аргумент должен быть числом")
    if value < 0:
        raise ValueError("Нельзя извлечь квадратный корень из отрицательного числа")
    return value ** 0.5


def factorial(n):
    """
    Вычисляет факториал числа.

    Факториал числа n (обозначается n!) - это произведение
    всех натуральных чисел от 1 до n включительно.

    :param n: Неотрицательное целое число
    :type n: int
    :return: Факториал числа n
    :rtype: int

    :raises TypeError: Если аргумент не является целым числом
    :raises ValueError: Если число отрицательное

    Примеры использования:

    >>> factorial(0)
    1
    >>> factorial(1)
    1
    >>> factorial(5)
    120
    >>> factorial(3)
    6

    >>> factorial(-1)
    Traceback (most recent call last):
        ...
    ValueError: Факториал определен только для неотрицательных целых чисел
    """
    if not isinstance(n, int):
        raise TypeError("Факториал определен только для целых чисел")
    if n < 0:
        raise ValueError("Факториал определен только для неотрицательных целых чисел")
    if n == 0 or n == 1:
        return 1
    result = 1
    for i in range(2, n + 1):
        result *= i
    return result