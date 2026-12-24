# ---------------------------------------------------------
# Author      : Aaditi ManojKumar Varma
# Description : Write a program which accepts one number
#               and prints all odd numbers till that
#               number.
#
# Function    : DisplayOdd(No)
#
# Input       : 10
# Output      : 1 3 5 7 9
# ---------------------------------------------------------

def DisplayOdd(No):
    for i in range(1, No + 1, 2):
        print(i, end=" ")

def main():
    A = int(input("Enter a number: "))

    DisplayOdd(A)

if __name__ == "__main__":
    main()