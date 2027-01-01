# ---------------------------------------------------------
# Author      : Aaditi ManojKumar Varma
# Description : Write a program which accepts one number
#               and displays below pattern.
#
# Function    : DisplayPattern(No)
#
# Input       : 5
# Output      :
#               *   *   *   *   *
#               *   *   *   *
#               *   *   *
#               *   *
#               *
# ---------------------------------------------------------

def DisplayPattern(No):

    for i in range(No):

        for j in range(No-i):
            print("*",end="   ")

        print()

def main():

    A = int(input("Enter a number : "))

    DisplayPattern(A)

if __name__ == "__main__":
    main()