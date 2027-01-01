# ---------------------------------------------------------
# Author      : Aaditi ManojKumar Varma
# Description : Write a program which accepts N numbers
#               from user and stores them into a list.
#               Return maximum number from that list.
#
# Function    : MaximumList()
#
# Input       : Number of elements : 7
#               Input Elements : 13 5 45 7 4 56 34
# Output      : 56
# ---------------------------------------------------------

def MaximumList(Data):

    Max = Data[0]

    for i in Data:

        if(i > Max):
            Max = i

    return Max

def main():

    A = int(input("Enter number of elements : "))

    Data = []

    for i in range(A):
        No = int(input("Enter element : "))
        Data.append(No)

    print("Input data :",Data)

    Ret = MaximumList(Data)

    print("Maximum number is :",Ret)

if __name__ == "__main__":
    main()