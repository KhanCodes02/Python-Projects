
import math

class Calculator:

  def addition(self,*args):

    #Validate minimum number of arguments
    if len(args)<2:
      raise ValueError("Addition requires at least two numbers")

    #Validate the type of arguments
    for num in args:
      if isinstance(num,bool) or not isinstance(num,(int,float)):
        raise TypeError("All arguments must be integers or floats")

    #Performs Addition
    result=0
    for num in args:
      result+=num
    return result


  def subtraction(self,*args):

    #Validate minimum number of arguments
    if len(args)<2:
      raise ValueError("Subtraction requires at least two numbers")

    #Validate the type of arguments
    for num in args:
      if isinstance(num,bool) or not isinstance(num,(int,float)):
        raise TypeError("All arguments must be integers or floats")

    #Performs Subtraction
    result=args[0]
    for num in args[1:]:
      result-=num
    return result


  def multiplication(self,*args):

    #Validate the minimum number of arguments
    if len(args)<2:
      raise ValueError("Multiplication requires at least two numbers")

    #Validate the type of arguments
    for num in args:
      if isinstance(num,bool) or not isinstance(num,(int,float)):
        raise TypeError("All arguments must be integers or floats")

    #Performs Multiplication
    result=args[0]
    for num in args[1:]:
      result*=num
    return result


  def modulus(self,*args):

    #Validate the minimum number of arguments
    if len(args)<2:
      raise ValueError("Modulus requires at least two numbers")

    #Validate the type of arguments
    for num in args:
      if isinstance(num,bool) or not isinstance(num,(int,float)):
        raise TypeError("All arguments must be integers or floats")

    #Performs Modulus
    result=args[0]
    for num in args[1:]:
      if num==0:
        raise ZeroDivisionError("Modulus by zero is invalid")
      result%=num
    return result


  def division(self,*args):

    #Validate the minimum number of arguments
    if len(args)<2:
      raise ValueError("Division requires at least two numbers")

    #Validate the type of arguments
    for num in args:
      if isinstance(num,bool) or not isinstance(num,(int,float)):
        raise TypeError("All arguments must be integers or floats")

    #Performs Division
    result=args[0]
    for num in args[1:]:
      if num==0:
        raise ZeroDivisionError("Division by zero is invalid")
      result/=num
    return result


  def floor_division(self,*args):

    #Validate the minimum number of arguments
    if len(args)<2:
      raise ValueError("Floor division requires at least two numbers")

    #Validate the type of arguments
    for num in args:
      if isinstance(num,bool) or not isinstance(num,(int,float)):
        raise TypeError("All arguments must be integers or floats")

    #Performs Floor Division
    result=args[0]
    for num in args[1:]:
      if num==0:
        raise ZeroDivisionError("Division by zero is invalid")
      result//=num
    return result


  def exponentiation(self,a,b):

    #Validate the type of arguments
    if isinstance(a,bool) or not isinstance(a,(int,float)):
      raise TypeError("All arguments must be integers or floats")
    if isinstance(b,bool) or not isinstance(b,(int,float)):
      raise TypeError("All arguments must be integers or floats")

    #Performs Exponentiation
    return a**b


  def square_root(self,a):

    #Validate the type of arguments
    if isinstance(a,bool) or not isinstance(a,(int,float)):
      raise TypeError("All arguments must be integers or floats")

    #Performs Square Root
    if a<0:
      raise ValueError("Square Root of negative number is not valid")
    return math.sqrt(a)


  def factorial(self,a):

    #Validate the type of arguments
    if isinstance(a,bool) or not isinstance(a,int):
      raise TypeError("All arguments must be integers")

    #Performs Factorial
    if a<0:
      raise ValueError("Factorial requires a non-negative integer")

    result=1
    for num in range(1,a+1):
      result*=num
    return result
