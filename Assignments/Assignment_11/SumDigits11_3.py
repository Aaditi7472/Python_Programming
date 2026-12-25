# Author : Aaditi ManojKumar Varma
# Description : Program to find the sum of digits of a number.
# Function : SumDigits()
# Input : 123
# Output : 6

def SumDigits(iNo):
    iSum = 0
    iNo = abs(iNo)

    while(iNo > 0):
        iDigit = iNo % 10
        iSum = iSum + iDigit
        iNo = iNo // 10

    print("Sum of digits :", iSum)


def main():
    print("Enter number : ")
    iValue = int(input())

    SumDigits(iValue)


if __name__ == "__main__":
    main()