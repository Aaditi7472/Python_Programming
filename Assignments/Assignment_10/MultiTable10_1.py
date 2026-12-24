# ---------------------------------------------------------
# Author      : Aaditi ManojKumar Varma
# Description : Write a program which accepts one number
#               and prints multiplication table of that
#               number.
#
# Function    : MultiTable(No)
#
# Input       : 4
# Output      : 4 8 12 16 20 24 28 32 36 40
# ---------------------------------------------------------

def MultiTable(No):
    for i in range(1, 11):
        print(No * i, end=" ")

def main():
    A = int(input("Enter a number: "))

    MultiTable(A)

if __name__ == "__main__":
    main()