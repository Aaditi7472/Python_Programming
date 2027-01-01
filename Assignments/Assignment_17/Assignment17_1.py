# ---------------------------------------------------------
# Author      : Aaditi ManojKumar Varma
# Description : Write a program which imports Arithmetic
#               module and performs all four operations.
#
# Module      : Arithmetic
#
# Input       : 10 5
# Output      : Addition       : 15
#               Subtraction    : 5
#               Multiplication : 50
#               Division       : 2.0
# ---------------------------------------------------------

import Arithmetic

def main():

    A = int(input("Enter first number : "))
    B = int(input("Enter second number : "))

    Ret = Arithmetic.Add(A,B)
    print("Addition is :",Ret)

    Ret = Arithmetic.Sub(A,B)
    print("Subtraction is :",Ret)

    Ret = Arithmetic.Mult(A,B)
    print("Multiplication is :",Ret)

    if(B != 0):
        Ret = Arithmetic.Div(A,B)
        print("Division is :",Ret)
    else:
        print("Division is not possible")

if __name__ == "__main__":
    main()