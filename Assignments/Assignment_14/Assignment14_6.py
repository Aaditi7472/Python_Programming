# ---------------------------------------------------------
# Author      : Aaditi ManojKumar Varma
# Description : Write lambda function which accepts one number
#               and returns true if number is odd otherwise false.
#
# Function    : Odd(no)
#
# Input       : 12
# Output      : False
# ---------------------------------------------------------

Odd = lambda no : no % 2 != 0 
def main():

    A = int(input("Enter a number : "))

    Ans = Odd(A)

    print("Number is Odd : ",Ans)

if __name__ == "__main__":
    main()
