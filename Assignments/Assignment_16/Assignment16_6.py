# ---------------------------------------------------------
# Author      : Aaditi ManojKumar Varma
# Description : Write a program which accepts number from
#               user and checks whether it is positive,
#               negative or zero.
#
# Function    : ChkNumber(No)
#
# Input       : 11
# Output      : Positive Number
# ---------------------------------------------------------

def ChkNumber(No):

    if(No > 0):
        print("Positive Number")
    elif(No < 0):
        print("Negative Number")
    else:
        print("Zero")

def main():

    A = int(input("Enter a number : "))

    ChkNumber(A)

if __name__ == "__main__":
    main()