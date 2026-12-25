# Author : Aaditi ManojKumar Varma
# Description : Program to find the reverse of a number.
# Function : ReverseNumber()
# Input : 123
# Output : 321

def ReverseNumber(iNo):
    iRev = 0
    iNo = abs(iNo)

    while(iNo > 0):
        iDigit = iNo % 10
        iRev = (iRev * 10) + iDigit
        iNo = iNo // 10

    print("Reverse number :", iRev)


def main():
    print("Enter number : ")
    iValue = int(input())

    ReverseNumber(iValue)


if __name__ == "__main__":
    main()