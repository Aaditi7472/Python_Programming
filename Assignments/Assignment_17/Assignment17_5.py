# ---------------------------------------------------------
# Author      : Aaditi ManojKumar Varma
# Description : Write a program which accepts one number
#               from user and checks whether number is prime or not.
#
# Function    : ChkPrime(No)
#
# Input       : 5
# Output      : It is Prime Number
# ---------------------------------------------------------

def ChkPrime(No):

    if(No <= 1):
        return False

    for i in range(2,No):

        if(No % i == 0):
            return False

    return True

def main():

    A = int(input("Enter a number : "))

    Ret = ChkPrime(A)

    if(Ret == True):
        print("It is Prime Number")
    else:
        print("It is Not Prime Number")

if __name__ == "__main__":
    main()