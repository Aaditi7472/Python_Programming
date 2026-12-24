# ---------------------------------------------------------
# Author      : Aaditi ManojKumar Varma
# Description : Write a program which accepts one number
#               and prints factorial of that number.
#
# Function    : Factorial(No)
#
# Input       : 5
# Output      : 120
# ---------------------------------------------------------

def Factorial(No):
    Fact = 1

    for i in range(1, No + 1):
        Fact = Fact * i

    print(Fact)

def main():
    A = int(input("Enter a number: "))

    Factorial(A)

if __name__ == "__main__":
    main()