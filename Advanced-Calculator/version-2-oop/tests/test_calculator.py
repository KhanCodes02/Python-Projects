import pytest
from calculator import Calculator

#Create Calculator object
calc = Calculator()


#==========================#
#     ADDITION TESTS       #
#==========================#

def test_addition():
  assert calc.addition(10,20,30)==60

def test_addition_negative():
  assert calc.addition(-10,20)==10

def test_addition_invalid_arguments():
  with pytest.raises(ValueError):
    calc.addition(10)

def test_addition_invalid_type():
  with pytest.raises(TypeError):
    calc.addition(10,"20")

def test_addition_boolean():
  with pytest.raises(TypeError):
    calc.addition(10,True)


#==========================#
#    SUBTRACTION TESTS     #
#==========================#

def test_subtraction():
  assert calc.subtraction(50,20,10)==20

def test_subtraction_negative():
  assert calc.subtraction(-10,-5)==-5

def test_subtraction_invalid_arguments():
  with pytest.raises(ValueError):
    calc.subtraction(10)

def test_subtraction_invalid_type():
  with pytest.raises(TypeError):
    calc.subtraction(10,"5")


#==========================#
#   MULTIPLICATION TESTS   #
#==========================#

def test_multiplication():
  assert calc.multiplication(2,3,4)==24

def test_multiplication_invalid_arguments():
  with pytest.raises(ValueError):
    calc.multiplication(5)

def test_multiplication_invalid_type():
  with pytest.raises(TypeError):
    calc.multiplication(5,"2")


#==========================#
#       DIVISION TESTS     #
#==========================#

def test_division():
  assert calc.division(100,5,2)==10

def test_division_by_zero():
  with pytest.raises(ZeroDivisionError):
    calc.division(10,0)


#==========================#
#    FLOOR DIVISION TESTS  #
#==========================#

def test_floor_division():
  assert calc.floor_division(100,3)==33

def test_floor_division_by_zero():
  with pytest.raises(ZeroDivisionError):
    calc.floor_division(10,0)


#==========================#
#       MODULUS TESTS      #
#==========================#

def test_modulus():
  assert calc.modulus(20,6)==2

def test_modulus_by_zero():
  with pytest.raises(ZeroDivisionError):
    calc.modulus(10,0)


#==========================#
#   EXPONENTIATION TESTS   #
#==========================#

def test_exponentiation():
  assert calc.exponentiation(2,3)==8

def test_exponentiation_invalid_type():
  with pytest.raises(TypeError):
    calc.exponentiation(2,"3")

def test_exponentiation_boolean():
  with pytest.raises(TypeError):
    calc.exponentiation(True,3)


#==========================#
#     SQUARE ROOT TESTS    #
#==========================#

def test_square_root():
  assert calc.square_root(25)==5

def test_square_root_decimal():
  assert calc.square_root(2)==pytest.approx(1.41421356)

def test_square_root_negative():
  with pytest.raises(ValueError):
    calc.square_root(-25)

def test_square_root_invalid_type():
  with pytest.raises(TypeError):
    calc.square_root("25")


#==========================#
#      FACTORIAL TESTS     #
#==========================#

def test_factorial():
  assert calc.factorial(5)==120

def test_factorial_zero():
  assert calc.factorial(0)==1

def test_factorial_negative():
  with pytest.raises(ValueError):
    calc.factorial(-5)

def test_factorial_invalid_type():
  with pytest.raises(TypeError):
    calc.factorial(5.5)

def test_factorial_boolean():
  with pytest.raises(TypeError):
    calc.factorial(True)
