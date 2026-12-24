# ---------------------------------------------------------
# Author      : Aaditi ManojKumar Varma
# Description : Write a program which accepts one number
#               and prints square of that number.
#
# Function    : Square(No)
#
# Input       : 5
# Output      : 25
# ---------------------------------------------------------

def Square(No):
    Ans = No * No
    print(Ans)

def main():
    A = int(input("Enter a number: "))

    Square(A)

if __name__ == "__main__":
    main()