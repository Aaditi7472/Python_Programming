# Author : Aaditi ManojKumar Varma
# Description : Program to check whether a number is palindrome or not.
# Function : ChkPalindrome()
# Input : 121
# Output : Palindrome

def ChkPalindrome(iNo):
    iTemp = iNo
    iRev = 0

    while(iNo > 0):
        iDigit = iNo % 10
        iRev = (iRev * 10) + iDigit
        iNo = iNo // 10

    if(iTemp == iRev):
        print("Palindrome")
    else:
        print("Not a Palindrome")


def main():
    print("Enter number : ")
    iValue = int(input())

    ChkPalindrome(iValue)


if __name__ == "__main__":
    main()