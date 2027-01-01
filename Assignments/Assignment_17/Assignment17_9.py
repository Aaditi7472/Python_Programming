# ---------------------------------------------------------
# Author      : Aaditi ManojKumar Varma
# Description : Write a program which accepts number from
#               user and returns number of digits in that number.
#
# Function    : CountDigits(No)
#
# Input       : 5187934
# Output      : 7
# ---------------------------------------------------------

def CountDigits(No):

    Count = 0

    while(No != 0):

        No = No // 10

        Count = Count + 1

    return Count

def main():

    A = int(input("Enter a number : "))

    Ret = CountDigits(abs(A))

    print("Number of digits are :",Ret)

if __name__ == "__main__":
    main()