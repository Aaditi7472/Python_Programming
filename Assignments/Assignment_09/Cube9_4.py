# ---------------------------------------------------------
# Author      : Aaditi ManojKumar Varma
# Description : Write a program which accepts one number
#               and prints cube of that number.
#
# Function    : Cube(No)
#
# Input       : 5
# Output      : 125
# ---------------------------------------------------------

def Cube(No):
    Ans = No * No * No
    print(Ans)

def main():
    A = int(input("Enter a number: "))

    Cube(A)

if __name__ == "__main__":
    main()