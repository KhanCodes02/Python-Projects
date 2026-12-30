import pytest
from calculator import (
    addition,
    subtraction,
    multiplication,
    modulus,
    division,
    floor_division,
    exponentiation,
    square_root,
    factorial
)


# ========================== #
#       TEST ADDITION        #
# ========================== #

def test_addition():
    assert addition(10, 20) == 30
    assert addition(1, 2, 3, 4) == 10
    assert addition(2.5, 3.5) == 6.0

def test_addition_invalid_arguments():
    with pytest.raises(ValueError):
        addition(10)

    with pytest.raises(TypeError):
        addition(10, "20")

    with pytest.raises(TypeError):
        addition(10, True)


# ========================== #
#      TEST SUBTRACTION      #
# ========================== #

def test_subtraction():
    assert subtraction(20, 10) == 10
    assert subtraction(20, 5, 3) == 12
    assert subtraction(10.5, 2.5) == 8.0

def test_subtraction_invalid_arguments():
    with pytest.raises(ValueError):
        subtraction(10)

    with pytest.raises(TypeError):
        subtraction(10, "5")

    with pytest.raises(TypeError):
        subtraction(10, True)


# ========================== #
#     TEST MULTIPLICATION    # 
# ========================== #

def test_multiplication():
    assert multiplication(5, 4) == 20
    assert multiplication(2, 3, 4) == 24
    assert multiplication(2.5, 2) == 5.0

def test_multiplication_invalid_arguments():
    with pytest.raises(ValueError):
        multiplication(5)

    with pytest.raises(TypeError):
        multiplication(5, "2")

    with pytest.raises(TypeError):
        multiplication(5, True)


# ========================== #
#       TEST MODULUS         #
# ========================== #

def test_modulus():
    assert modulus(10, 3) == 1
    assert modulus(20, 6, 4) == 2
    assert modulus(10.5, 3) == 1.5

def test_modulus_invalid_arguments():
    with pytest.raises(ValueError):
        modulus(10)

    with pytest.raises(TypeError):
        modulus(10, "3")

    with pytest.raises(TypeError):
        modulus(10, True)

    with pytest.raises(ZeroDivisionError):
        modulus(10, 0)


# ========================== #
#       TEST DIVISION        #
# ========================== #

def test_division():
    assert division(20, 5) == 4
    assert division(100, 5, 2) == 10
    assert division(7, 2) == 3.5

def test_division_invalid_arguments():
    with pytest.raises(ValueError):
        division(10)

    with pytest.raises(TypeError):
        division(10, "2")

    with pytest.raises(TypeError):
        division(10, True)

    with pytest.raises(ZeroDivisionError):
        division(10, 0)


# ========================== #
#     TEST FLOOR DIVISION    #
# ========================== #

def test_floor_division():
    assert floor_division(10, 3) == 3
    assert floor_division(100, 5, 2) == 10
    assert floor_division(7, 2) == 3

def test_floor_division_invalid_arguments():
    with pytest.raises(ValueError):
        floor_division(10)

    with pytest.raises(TypeError):
        floor_division(10, "2")

    with pytest.raises(TypeError):
        floor_division(10, True)

    with pytest.raises(ZeroDivisionError):
        floor_division(10, 0)


# ========================== #
#    TEST EXPONENTIATION     #
# ========================== #

def test_exponentiation():
    assert exponentiation(2, 3) == 8
    assert exponentiation(5, 0) == 1
    assert exponentiation(2, -2) == 0.25
    assert exponentiation(2.5, 2) == 6.25

def test_exponentiation_invalid_arguments():
    with pytest.raises(TypeError):
        exponentiation("2", 3)

    with pytest.raises(TypeError):
        exponentiation(2, "3")

    with pytest.raises(TypeError):
        exponentiation(True, 3)

    with pytest.raises(TypeError):
        exponentiation(2, False)


# ========================== #
#      TEST SQUARE ROOT      #
# ========================== #

def test_square_root():
    assert square_root(25) == 5
    assert square_root(0) == 0
    assert square_root(2) == pytest.approx(1.41421356)

def test_square_root_invalid_arguments():
    with pytest.raises(TypeError):
        square_root("25")

    with pytest.raises(TypeError):
        square_root(True)

    with pytest.raises(ValueError):
        square_root(-25)


# ========================== #
#       TEST FACTORIAL       #
# ========================== #

def test_factorial():
    assert factorial(5) == 120
    assert factorial(0) == 1
    assert factorial(1) == 1
    assert factorial(4) == 24

def test_factorial_invalid_arguments():
    with pytest.raises(TypeError):
        factorial(3.5)

    with pytest.raises(TypeError):
        factorial("5")

    with pytest.raises(TypeError):
        factorial(True)

    with pytest.raises(ValueError):
        factorial(-5)