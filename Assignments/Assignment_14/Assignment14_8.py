# ---------------------------------------------------------
# Author      : Aaditi ManojKumar Varma
# Description : Write lambda function which accepts two numbers
#               and returns its addition 
# Function    : Addition(no1,no2)
#
# Input       : 4 + 5
# Output      : 9
# ---------------------------------------------------------

Addition = lambda no1,no2: no1 + no2 
def main():

    A = int(input("Enter first number : "))
    B = int(input("Enter second number : "))

    Ans = Addition(A,B)

    print("Addition of two numbers is :",Ans)

if __name__ == "__main__":
    main()
