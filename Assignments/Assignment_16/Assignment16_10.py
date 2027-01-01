# ---------------------------------------------------------
# Author      : Aaditi ManojKumar Varma
# Description : Write a program which accepts name from
#               user and displays length of its name.
#
# Function    : DisplayLength(Name)
#
# Input       : Marvellous
# Output      : 10
# ---------------------------------------------------------

def DisplayLength(Name):

    Ans = len(Name)

    return Ans

def main():

    A = input("Enter your name : ")

    Ret = DisplayLength(A)

    print("Length of name is :",Ret)

if __name__ == "__main__":
    main()