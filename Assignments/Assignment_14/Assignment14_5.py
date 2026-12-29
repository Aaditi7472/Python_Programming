# ---------------------------------------------------------
# Author      : Aaditi ManojKumar Varma
# Description : Write lambda function which accepts one number
#               and returns true if number is even otherwise false.
#
# Function    : Even(no)
#
# Input       : 12
# Output      : True
# ---------------------------------------------------------

Even = lambda no : no % 2 == 0 
def main():

    A = int(input("Enter a number : "))

    Ans = Even(A)

    print("Number is Even : ",Ans)

if __name__ == "__main__":
    main()
