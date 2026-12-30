from calculator import (
  addition,
  subtraction,
  multiplication,
  division,
  floor_division,
  modulus,
  exponentiation,
  square_root,
  factorial
)

from history import (
  add_history,
  show_history,
  clear_history
)


#==========================#
#       MAIN FUNCTION      #
#==========================#

def main():

  #==========================#
  #       MAIN MENU          #
  #==========================#

  while True:

    try:
      choice=int(input("""
      #========================#
      #  ADVANCED CALCULATOR   #
      #========================#

      1. Basic Operations
      2. Advanced Operations
      3. View History
      4. Clear History
      5. Exit

      Enter your choice: """))

      print()

      #==========================#
      #    BASIC OPERATIONS      #
      #==========================#

      if choice==1:

        print("""
      #===========================#
      # BASIC OPERATIONS SELECTED #
      #===========================#""")

        while True:

          operations=input("""
          1.Addition
          2.Subtraction
          3.Multiplication
          4.Division
          5.Floor Division
          6.Modulus
          7.Exponentiation
          B.Back to Main Menu

          Enter your operation: """)

          if operations.upper()=="B":
            break

          elif operations in ("1","2","3","4","5","6"):

            try:

              #Take number of inputs
              count=int(input("How many numbers do you want to enter? : "))

              #Collect numbers
              numbers=[]

              for i in range(count):
                num=float(input(f"Enter number {i+1}: "))
                numbers.append(num)

              #Perform selected operation
              if operations=="1":
                result=addition(*numbers)
                operation="Addition"
                expression=" + ".join(map(str,numbers))

              elif operations=="2":
                result=subtraction(*numbers)
                operation="Subtraction"
                expression=" - ".join(map(str,numbers))

              elif operations=="3":
                result=multiplication(*numbers)
                operation="Multiplication"
                expression=" * ".join(map(str,numbers))

              elif operations=="4":
                result=division(*numbers)
                operation="Division"
                expression=" / ".join(map(str,numbers))

              elif operations=="5":
                result=floor_division(*numbers)
                operation="Floor Division"
                expression=" // ".join(map(str,numbers))

              elif operations=="6":
                result=modulus(*numbers)
                operation="Modulus"
                expression=" % ".join(map(str,numbers))

              #Store calculation in history
              add_history(operation,expression,result)

              print("Result:",result)

            except (ValueError,TypeError,ZeroDivisionError) as e:
              print("Error:",e)

          elif operations=="7":

            try:

              #Take base and exponent
              base=float(input("Enter the base: "))
              exponent=float(input("Enter the exponent: "))

              #Perform Exponentiation
              result=exponentiation(base,exponent)

              expression=f"{base} ** {exponent}"

              #Store calculation in history
              add_history("Exponentiation",expression,result)

              print("Result:",result)

            except (ValueError,TypeError,ZeroDivisionError) as e:
              print("Error:",e)

          else:
            print("Invalid Operation")


      #==========================#
      #    ADVANCED OPERATIONS   #
      #==========================#

      elif choice==2:

        print("""
      #==============================#
      # ADVANCED OPERATIONS SELECTED #
      #==============================#""")

        while True:

          operations=input("""
          1.Square Root
          2.Factorial
          B.Back to Main Menu

          Enter your operation: """)

          if operations.upper()=="B":
            break

          elif operations=="1":

            try:

              #Take number as input
              num=float(input("Enter a number: "))

              #Perform Square Root
              result=square_root(num)

              expression=f"√{num}"

              #Store calculation in history
              add_history("Square Root",expression,result)

              print("Result:",result)

            except (ValueError,TypeError) as e:
              print("Error:",e)

          elif operations=="2":

            try:

              #Take integer as input
              num=int(input("Enter a non-negative integer: "))

              #Perform Factorial
              result=factorial(num)

              expression=f"{num}!"

              #Store calculation in history
              add_history("Factorial",expression,result)

              print("Result:",result)

            except (ValueError,TypeError) as e:
              print("Error:",e)

          else:
            print("Invalid Operation")


      #==========================#
      #      VIEW HISTORY        #
      #==========================#

      elif choice==3:

        show_history()


      #==========================#
      #      CLEAR HISTORY       #
      #==========================#

      elif choice==4:

        clear_history()


      #==========================#
      #          EXIT            #
      #==========================#

      elif choice==5:

        print("Thank you for using!!!")
        break

      else:
        print("Invalid Choice")

    except ValueError:
      print("Please enter a valid numeric menu choice.")


#==========================#
#     PROGRAM EXECUTION    #
#==========================#

if __name__ == "__main__":
  main()
