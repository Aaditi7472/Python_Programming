# ---------------------------------------------------------
# Author      : Aaditi ManojKumar Varma
# Description : Write a program which accepts N numbers
#               from user and stores them into a list.
#               Return addition of all elements from that list.
#
# Function    : AdditionList()
#
# Input       : Number of elements : 6
#               Input Elements : 13 5 45 7 4 56
# Output      : 130
# ---------------------------------------------------------

def AdditionList(Data):

    Sum = 0

    for i in Data:
        Sum = Sum + i

    return Sum

def main():

    A = int(input("Enter number of elements : "))

    Data = []

    for i in range(A):
        No = int(input("Enter element : "))
        Data.append(No)

    print("Input data :",Data)

    Ret = AdditionList(Data)

    print("Addition of all elements :",Ret)

if __name__ == "__main__":
    main()