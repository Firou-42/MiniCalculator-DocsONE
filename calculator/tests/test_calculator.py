"""
Модуль тестов для библиотеки MiniCalculator.

Использует pytest для тестирования всех функций.
"""

import pytest
from calculator.core import add, subtract, multiply, divide
from calculator.advanced import power, sqrt, factorial


class TestAdd:
    """Тесты для функции add()."""

    def test_add_positive_numbers(self):
        """Сложение положительных чисел."""
        assert add(2, 3) == 5
        assert add(10, 20) == 30

    def test_add_negative_numbers(self):
        """Сложение отрицательных чисел."""
        assert add(-2, -3) == -5
        assert add(-1, -1) == -2

    def test_add_mixed_numbers(self):
        """Сложение чисел с разными знаками."""
        assert add(-5, 3) == -2
        assert add(5, -3) == 2

    def test_add_floats(self):
        """Сложение чисел с плавающей точкой."""
        assert add(2.5, 3.1) == 5.6
        assert add(0.1, 0.2) == pytest.approx(0.3)

    def test_add_zeros(self):
        """Сложение с нулем."""
        assert add(0, 0) == 0
        assert add(5, 0) == 5
        assert add(0, 5) == 5

    def test_add_type_error(self):
        """Проверка обработки некорректных типов."""
        with pytest.raises(TypeError):
            add("a", "b")
        with pytest.raises(TypeError):
            add(5, "5")


class TestSubtract:
    """Тесты для функции subtract()."""

    def test_subtract_positive_numbers(self):
        """Вычитание положительных чисел."""
        assert subtract(5, 3) == 2
        assert subtract(10, 7) == 3

    def test_subtract_negative_result(self):
        """Вычитание с отрицательным результатом."""
        assert subtract(3, 5) == -2

    def test_subtract_floats(self):
        """Вычитание чисел с плавающей точкой."""
        assert subtract(5.5, 2.3) == 3.2

    def test_subtract_type_error(self):
        """Проверка обработки некорректных типов."""
        with pytest.raises(TypeError):
            subtract("a", "b")


class TestMultiply:
    """Тесты для функции multiply()."""

    def test_multiply_positive_numbers(self):
        """Умножение положительных чисел."""
        assert multiply(3, 4) == 12
        assert multiply(5, 6) == 30

    def test_multiply_negative_numbers(self):
        """Умножение отрицательных чисел."""
        assert multiply(-2, -3) == 6
        assert multiply(-5, -4) == 20

    def test_multiply_mixed_signs(self):
        """Умножение чисел с разными знаками."""
        assert multiply(-2, 3) == -6
        assert multiply(2, -3) == -6

    def test_multiply_by_zero(self):
        """Умножение на ноль."""
        assert multiply(5, 0) == 0
        assert multiply(0, 5) == 0

    def test_multiply_floats(self):
        """Умножение чисел с плавающей точкой."""
        assert multiply(2.5, 4) == 10.0

    def test_multiply_type_error(self):
        """Проверка обработки некорректных типов."""
        with pytest.raises(TypeError):
            multiply("a", "b")


class TestDivide:
    """Тесты для функции divide()."""

    def test_divide_positive_numbers(self):
        """Деление положительных чисел."""
        assert divide(10, 2) == 5.0
        assert divide(7, 2) == 3.5

    def test_divide_negative_numbers(self):
        """Деление отрицательных чисел."""
        assert divide(-10, -2) == 5.0

    def test_divide_mixed_signs(self):
        """Деление чисел с разными знаками."""
        assert divide(-10, 2) == -5.0
        assert divide(10, -2) == -5.0

    def test_divide_by_zero(self):
        """Деление на ноль."""
        with pytest.raises(ZeroDivisionError):
            divide(10, 0)

    def test_divide_floats(self):
        """Деление чисел с плавающей точкой."""
        assert divide(5.0, 2.0) == 2.5

    def test_divide_type_error(self):
        """Проверка обработки некорректных типов."""
        with pytest.raises(TypeError):
            divide("a", "b")


class TestPower:
    """Тесты для функции power()."""

    def test_power_positive_exponent(self):
        """Возведение в положительную степень."""
        assert power(2, 3) == 8
        assert power(5, 2) == 25

    def test_power_zero_exponent(self):
        """Возведение в нулевую степень."""
        assert power(5, 0) == 1
        assert power(100, 0) == 1

    def test_power_negative_exponent(self):
        """Возведение в отрицательную степень."""
        assert power(2, -1) == 0.5
        assert power(5, -2) == 0.04

    def test_power_fractional_exponent(self):
        """Возведение в дробную степень."""
        assert power(4, 0.5) == 2.0
        assert power(8, 1/3) == pytest.approx(2.0)

    def test_power_invalid(self):
        """Проверка некорректных значений."""
        with pytest.raises(ValueError):
            power(-1, 0.5)


class TestSqrt:
    """Тесты для функции sqrt()."""

    def test_sqrt_perfect_squares(self):
        """Квадратный корень из полных квадратов."""
        assert sqrt(4) == 2.0
        assert sqrt(9) == 3.0
        assert sqrt(16) == 4.0

    def test_sqrt_non_perfect(self):
        """Квадратный корень из неполных квадратов."""
        assert sqrt(2) == pytest.approx(1.414, rel=1e-3)

    def test_sqrt_zero(self):
        """Квадратный корень из нуля."""
        assert sqrt(0) == 0.0

    def test_sqrt_negative(self):
        """Квадратный корень из отрицательного числа."""
        with pytest.raises(ValueError):
            sqrt(-1)


class TestFactorial:
    """Тесты для функции factorial()."""

    def test_factorial_zero(self):
        """Факториал нуля."""
        assert factorial(0) == 1

    def test_factorial_one(self):
        """Факториал единицы."""
        assert factorial(1) == 1

    def test_factorial_positive(self):
        """Факториал положительных чисел."""
        assert factorial(5) == 120
        assert factorial(3) == 6
        assert factorial(10) == 3628800

    def test_factorial_negative(self):
        """Факториал отрицательного числа."""
        with pytest.raises(ValueError):
            factorial(-1)

    def test_factorial_type_error(self):
        """Факториал нецелого числа."""
        with pytest.raises(TypeError):
            factorial(3.5)