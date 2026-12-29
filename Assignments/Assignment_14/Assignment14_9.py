# ---------------------------------------------------------
# Author      : Aaditi ManojKumar Varma
# Description : Write lambda function which accepts two numbers
#               and returns its Multiplication
#  
# Function    : Multiplication(no1,no2)
#
# Input       : 4 * 5
# Output      : 20
# ---------------------------------------------------------

Multiplication = lambda no1,no2: no1 * no2 
def main():

    A = int(input("Enter first number : "))
    B = int(input("Enter second number : "))

    Ans = Multiplication(A,B)

    print("Multiplication of two numbers is :",Ans)

if __name__ == "__main__":
    main()
