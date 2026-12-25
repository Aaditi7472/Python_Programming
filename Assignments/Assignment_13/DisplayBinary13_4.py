# Author : Aaditi ManojKumar Varma
# Description : Program to print binary equivalent of a number.
# Function : DisplayBinary()
# Input : 10
# Output : 1010

def DisplayBinary(iNo):
    iBinary = ""

    while(iNo > 0):
        iDigit = iNo % 2
        iBinary = str(iDigit) + iBinary
        iNo = iNo // 2

    print("Binary Equivalent :", iBinary)


def main():
    print("Enter number : ")
    iValue = int(input())

    DisplayBinary(iValue)


if __name__ == "__main__":
    main()