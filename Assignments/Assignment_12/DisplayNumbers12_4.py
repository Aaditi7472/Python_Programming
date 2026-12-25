# Author : Aaditi ManojKumar Varma
# Description : Program to print numbers starting from 1.
# Function : DisplayNumbers()
# Input : 5
# Output : 1 2 3 4 5

def DisplayNumbers(iNo):
    for i in range(1, iNo + 1):
        print(i, end=" ")


def main():
    print("Enter number : ")
    iValue = int(input())

    DisplayNumbers(iValue)


if __name__ == "__main__":
    main()