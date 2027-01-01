# ---------------------------------------------------------
# Author      : Aaditi ManojKumar Varma
# Description : Write a program which contains one function
#               named Add() which accepts two numbers and
#               returns addition of those two numbers.
#
# Function    : Add(No1,No2)
#
# Input       : 11 5
# Output      : 16
# ---------------------------------------------------------

def Add(No1,No2):

    Ans = No1 + No2

    return Ans

def main():

    A = int(input("Enter first number : "))
    B = int(input("Enter second number : "))

    Ret = Add(A,B)

    print("Addition is :",Ret)

if __name__ == "__main__":
    main()