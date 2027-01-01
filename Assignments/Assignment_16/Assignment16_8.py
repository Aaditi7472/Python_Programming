# ---------------------------------------------------------
# Author      : Aaditi ManojKumar Varma
# Description : Write a program which accepts number from
#               user and prints that number of '*' on screen.
#
# Function    : Display(No)
#
# Input       : 5
# Output      : * * * * *
# ---------------------------------------------------------

def Display(No):

    for i in range(No):
        print("*",end=" ")

def main():

    A = int(input("Enter a number : "))

    Display(A)

if __name__ == "__main__":
    main()