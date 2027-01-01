# ---------------------------------------------------------
# Author      : Aaditi ManojKumar Varma
# Description : Write a program which accepts one number
#               and displays below pattern.
#
# Function    : DisplayPattern(No)
#
# Input       : 5
# Output      :
#               1  2  3  4  5
#               1  2  3  4  5
#               1  2  3  4  5
#               1  2  3  4  5
#               1  2  3  4  5
# ---------------------------------------------------------

def DisplayPattern(No):

    for i in range(No):

        for j in range(1,No+1):
            print(j,end="  ")

        print()

def main():

    A = int(input("Enter a number : "))

    DisplayPattern(A)

if __name__ == "__main__":
    main()