# Author : Aaditi ManojKumar Varma
# Description : Program to print numbers in reverse order.
# Function : DisplayReverse()
# Input : 5
# Output : 5 4 3 2 1

def DisplayReverse(iNo):
    for i in range(iNo, 0, -1):
        print(i, end=" ")


def main():
    print("Enter number : ")
    iValue = int(input())

    DisplayReverse(iValue)


if __name__ == "__main__":
    main()