# ---------------------------------------------------------
# Author      : Aaditi ManojKumar Varma
# Description : Write a program which contains one function
#               named ChkNum() to check even or odd number.
#
# Function    : ChkNum(No)
#
# Input       : 11
# Output      : Odd Number
# ---------------------------------------------------------

def ChkNum(No):
    if(No % 2 == 0):
        print("Even Number")
    else:
        print("Odd Number")

def main():
    
    A = int(input("Enter a number : "))

    ChkNum(A)

if __name__ == "__main__":
    main()