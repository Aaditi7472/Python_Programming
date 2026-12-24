# ---------------------------------------------------------
# Author      : Aaditi ManojKumar Varma
# Description : Write a program which accepts one number
#               and checks whether it is divisible by 3
#               and 5.
#
# Function    : ChkDivisible(No)
#
# Input       : 15
# Output      : Divisible by 3 and 5
# ---------------------------------------------------------

def ChkDivisible(No):
    if((No % 3 == 0) and (No % 5 == 0)):
        print("Divisible by 3 and 5")

    else:
        print("Not divisible by 3 and 5")

def main():
    A = int(input("Enter a number: "))

    ChkDivisible(A)

if __name__ == "__main__":
    main()