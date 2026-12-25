# Author : Aaditi ManojKumar Varma
# Description : Program to print factors of a number.
# Function : DisplayFactors()
# Input : 12
# Output : 1 2 3 4 6 12

def DisplayFactors(iNo):
    for i in range(1, iNo + 1):
        if(iNo % i == 0):
            print(i, end=" ")


def main():
    print("Enter number : ")
    iValue = int(input())

    DisplayFactors(iValue)


if __name__ == "__main__":
    main()