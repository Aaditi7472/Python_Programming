# Author : Aaditi ManojKumar Varma
# Description : Program to count the digits in a number.
# Function : CountDigits()
# Input : 7521
# Output : 4

def CountDigits(iNo):
    iCnt = 0

    if(iNo == 0):
        iCnt = 1
    else:
        iNo = abs(iNo)

        while(iNo > 0):
            iNo = iNo // 10
            iCnt = iCnt + 1

    print("Count of digits :", iCnt)


def main():
    print("Enter number : ")
    iValue = int(input())

    CountDigits(iValue)


if __name__ == "__main__":
    main()