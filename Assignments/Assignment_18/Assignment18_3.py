# ---------------------------------------------------------
# Author      : Aaditi ManojKumar Varma
# Description : Write a program which accepts N numbers
#               from user and stores them into a list.
#               Return minimum number from that list.
#
# Function    : MinimumList()
#
# Input       : Number of elements : 4
#               Input Elements : 13 5 45 7
# Output      : 5
# ---------------------------------------------------------

def MinimumList(Data):

    Min = Data[0]

    for i in Data:

        if(i < Min):
            Min = i

    return Min

def main():

    A = int(input("Enter number of elements : "))

    Data = []

    for i in range(A):
        No = int(input("Enter element : "))
        Data.append(No)

    print("Input data :",Data)

    Ret = MinimumList(Data)

    print("Minimum number is :",Ret)

if __name__ == "__main__":
    main()