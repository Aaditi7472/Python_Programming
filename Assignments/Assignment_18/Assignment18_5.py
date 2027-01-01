# ---------------------------------------------------------
# Author      : Aaditi ManojKumar Varma
# Description : Write a program which accepts N numbers
#               from user and stores them into a list.
#               Return addition of all prime numbers from that list.
#
# Function    : ListPrime()
#
# Module      : MarvellousNum
#
# Input       : Number of elements : 11
#               Input Elements : 13 5 45 7 4 56 10 34 2 5 8
# Output      : 32
# ---------------------------------------------------------

import MarvellousNum

def ListPrime(Data):

    Sum = 0

    for i in Data:

        Ret = MarvellousNum.ChkPrime(i)

        if(Ret == True):
            Sum = Sum + i

    return Sum

def main():

    A = int(input("Enter number of elements : "))

    Data = []

    for i in range(A):
        No = int(input("Enter element : "))
        Data.append(No)

    print("Input data :",Data)

    Ret = ListPrime(Data)

    print("Addition of prime numbers is :",Ret)

if __name__ == "__main__":
    main()