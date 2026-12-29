# ---------------------------------------------------------
# Author      : Aaditi ManojKumar Varma
# Description : Write lambda function which accepts one number
#               and returns cube of that number.
#
# Function    : Cube(no)
#
# Input       : 5
# Output      : 125
# ---------------------------------------------------------

Cube = lambda no : no*no*no

def main():

    A = int(input("Enter a number : "))

    Ans = Cube(A)
    print(Ans)

if __name__ == "__main__":
    main()
