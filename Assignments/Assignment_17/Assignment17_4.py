# ---------------------------------------------------------
# Author      : Aaditi ManojKumar Varma
# Description : Write a program which accepts one number
#               from user and returns addition of its factors.
#
# Function    : SumFactors(No)
#
# Input       : 12
# Output      : 16
#               (1+2+3+4+6)
# ---------------------------------------------------------

def SumFactors(No):

    Sum = 0

    for i in range(1,No):

        if(No % i == 0):
            Sum = Sum + i

    return Sum

def main():

    A = int(input("Enter a number : "))

    Ret = SumFactors(A)

    print("Addition of factors is :",Ret)

if __name__ == "__main__":
    main()