# Author : Aaditi ManojKumar Varma
# Description : Program to check whether a number is perfect or not.
# Function : ChkPerfect()
# Input : 6
# Output : Perfect Number

def ChkPerfect(iNo):
    iSum = 0

    for i in range(1, iNo):
        if(iNo % i == 0):
            iSum = iSum + i

    if(iSum == iNo and iNo > 0):
        print("Perfect Number")
    else:
        print("Not a Perfect Number")


def main():
    print("Enter number : ")
    iValue = int(input())

    ChkPerfect(iValue)


if __name__ == "__main__":
    main()