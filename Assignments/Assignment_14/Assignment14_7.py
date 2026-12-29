# ---------------------------------------------------------
# Author      : Aaditi ManojKumar Varma
# Description : Write lambda function which accepts one number
#               and returns true if number is divisible by 5 otherwise false.
#
# Function    : Divisible(no)
#
# Input       : 25
# Output      : True
# ---------------------------------------------------------

Divisible = lambda no : no % 5 == 0 
def main():

    A = int(input("Enter a number : "))

    Ans = Divisible(A)

    print("Number is Divisible by 5 : ",Ans)

if __name__ == "__main__":
    main()
