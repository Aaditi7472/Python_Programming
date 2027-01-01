# ---------------------------------------------------------
# Author      : Aaditi ManojKumar Varma
# Description : Write a program which accepts one number
#               from user and returns its factorial.
#
# Function    : Factorial(No)
#
# Input       : 5
# Output      : 120
# ---------------------------------------------------------

def Factorial(No):

    Ans = 1

    for i in range(1,No + 1):
        Ans = Ans * i

    return Ans

def main():

    A = int(input("Enter a number : "))

    Ret = Factorial(A)

    print("Factorial is :",Ret)

if __name__ == "__main__":
    main()