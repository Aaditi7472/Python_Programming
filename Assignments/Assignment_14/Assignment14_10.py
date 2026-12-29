# ---------------------------------------------------------
# Author      : Aaditi ManojKumar Varma
# Description : Write lambda function which accepts three numbers
#               and returns its largest number
#  
# Function    : Greater(no1,no2,no3)
#
# Input       : 4 * 5
# Output      : 20
# ---------------------------------------------------------

Greater = lambda no1,no2,no3 : max(no1,no2,no3)
 
def main():

    A = int(input("Enter first number : "))
    B = int(input("Enter second number : "))
    C = int(input("Enter third number : "))

    Ans = Greater(A,B,C)

    print("Largest number is :",Ans)

if __name__ == "__main__":
    main()
