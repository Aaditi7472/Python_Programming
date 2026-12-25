# Author : Aaditi ManojKumar Varma
# Description : Program to check whether a number is prime or not.
# Function : ChkPrime()
# Input : 11
# Output : Prime Number

def ChkPrime(iNo):
    iCnt = 0

    for i in range(2, iNo):
        if(iNo % i == 0):
            iCnt = 1
            break

    if(iCnt == 0 and iNo > 1):
        print("Prime Number")
    else:
        print("Not a Prime Number")


def main():
    print("Enter number : ")
    iValue = int(input())

    ChkPrime(iValue)


if __name__ == "__main__":
    main()