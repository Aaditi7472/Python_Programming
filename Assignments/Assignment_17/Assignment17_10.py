# ---------------------------------------------------------
# Author      : Aaditi ManojKumar Varma
# Description : Write a program which accepts number from
#               user and returns addition of digits in that number.
#
# Function    : SumDigits(No)
#
# Input       : 5187934
# Output      : 37
# ---------------------------------------------------------

def SumDigits(No):

    Sum = 0

    while(No != 0):

        Digit = No % 10

        Sum = Sum + Digit

        No = No // 10

    return Sum

def main():

    A = int(input("Enter a number : "))

    Ret = SumDigits(abs(A))

    print("Addition of digits is :",Ret)

if __name__ == "__main__":
    main()