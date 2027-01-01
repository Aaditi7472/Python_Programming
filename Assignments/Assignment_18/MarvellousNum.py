# ---------------------------------------------------------
# Author      : Aaditi ManojKumar Varma
# Description : Create user defined module which contains
#               function to check whether number is prime or not.
#
# Function    : ChkPrime()
# ---------------------------------------------------------

def ChkPrime(No):

    if(No <= 1):
        return False

    for i in range(2,No):

        if(No % i == 0):
            return False

    return True