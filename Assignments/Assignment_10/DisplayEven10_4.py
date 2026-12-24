# ---------------------------------------------------------
# Author      : Aaditi ManojKumar Varma
# Description : Write a program which accepts one number
#               and prints all even numbers till that
#               number.
#
# Function    : DisplayEven(No)
#
# Input       : 10
# Output      : 2 4 6 8 10
# ---------------------------------------------------------

def DisplayEven(No):
    for i in range(2, No + 1, 2):
        print(i, end=" ")

def main():
    A = int(input("Enter a number: "))

    DisplayEven(A)

if __name__ == "__main__":
    main()