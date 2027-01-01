# ---------------------------------------------------------
# Author      : Aaditi ManojKumar Varma
# Description : Write a program which contains one function
#               that accepts one number and returns True
#               if number is divisible by 5 otherwise False.
#
# Function    : ChkDivisible(No)
#
# Input       : 25
# Output      : True
# ---------------------------------------------------------

def ChkDivisible(No):

    if(No % 5 == 0):
        return True
    else:
        return False

def main():

    A = int(input("Enter a number : "))

    Ret = ChkDivisible(A)

    print(Ret)

if __name__ == "__main__":
    main()