# Author : Aaditi ManojKumar Varma
# Description : Program to perform arithmetic operations on two numbers.
# Function : Arithmetic()
# Input : 10 5
# Output : Addition : 15
#          Subtraction : 5
#          Multiplication : 50
#          Division : 2.0

def Arithmetic(iNo1, iNo2):
    print("Addition :", iNo1 + iNo2)
    print("Subtraction :", iNo1 - iNo2)
    print("Multiplication :", iNo1 * iNo2)

    if(iNo2 != 0):
        print("Division :", iNo1 / iNo2)
    else:
        print("Division is not possible")


def main():
    print("Enter first number : ")
    iValue1 = int(input())

    print("Enter second number : ")
    iValue2 = int(input())

    Arithmetic(iValue1, iValue2)


if __name__ == "__main__":
    main()