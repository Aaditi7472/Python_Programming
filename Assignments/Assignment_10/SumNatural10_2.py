# ---------------------------------------------------------
# Author      : Aaditi ManojKumar Varma
# Description : Write a program which accepts one number
#               and prints sum of first N natural numbers.
#
# Function    : SumNatural(No)
#
# Input       : 5
# Output      : 15
# ---------------------------------------------------------

def SumNatural(No):
    Sum = 0

    for i in range(1, No + 1):
        Sum = Sum + i

    print(Sum)

def main():
    A = int(input("Enter a number: "))

    SumNatural(A)

if __name__ == "__main__":
    main()