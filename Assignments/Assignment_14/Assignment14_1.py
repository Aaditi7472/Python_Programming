# ---------------------------------------------------------
# Author      : Aaditi ManojKumar Varma
# Description : Write lambda function which accepts one number
#               and return square of that number.
#
# Function    : Square(No)
#
# Input       : 5
# Output      : 25
# ---------------------------------------------------------

Square = lambda No :No * No

def main():
    A = int(input("Enter a number: "))

    Ans = Square(A)
    print(Ans)

if __name__ == "__main__":
    main()
