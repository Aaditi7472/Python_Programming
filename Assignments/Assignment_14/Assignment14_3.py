# ---------------------------------------------------------
# Author      : Aaditi ManojKumar Varma
# Description : Write lambda function which accepts two number
#               and returns maximum of that number.
#
# Function    : Maximum
#
# Input       : 21 32
# Output      : 32
# ---------------------------------------------------------

Maximum = lambda no1,no2 : no1 if no1 > no2 else no2
def main():

    A = int(input("Enter first number : "))
    B = int(input("Enter second number : "))

    Ans = Maximum(A,B)
    print("Maximum number is : ",Ans)

if __name__ == "__main__":
    main()
