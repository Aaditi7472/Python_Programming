# ---------------------------------------------------------
# Author      : Aaditi ManojKumar Varma
# Description : Write lambda function which accepts two number
#               and returns minimum of that number.
#
# Function    : Minimum(no1,no2)
#
# Input       : 21 11
# Output      : 11
# ---------------------------------------------------------

Minimum = lambda no1,no2 : min (no1,no2)
def main():

    A = int(input("Enter first number : "))
    B = int(input("Enter second number : "))

    Ans = Minimum(A,B)
    print("Minimum number is : ",Ans)

if __name__ == "__main__":
    main()
