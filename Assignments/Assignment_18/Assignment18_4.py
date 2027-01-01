# ---------------------------------------------------------
# Author      : Aaditi ManojKumar Varma
# Description : Write a program which accepts N numbers
#               from user and stores them into a list.
#               Accept one another number from user and
#               return frequency of that number from list.
#
# Function    : FrequencyList()
#
# Input       : Number of elements : 11
#               Input Elements : 13 5 45 7 4 56 5 34 2 5 65
#               Element to search : 5
# Output      : 3
# ---------------------------------------------------------

def FrequencyList(Data,No):

    Count = 0

    for i in Data:

        if(i == No):
            Count = Count + 1

    return Count

def main():

    A = int(input("Enter number of elements : "))

    Data = []

    for i in range(A):
        No = int(input("Enter element : "))
        Data.append(No)

    print("Input data :",Data)

    B = int(input("Enter element to search : "))

    Ret = FrequencyList(Data,B)

    print("Frequency of element is :",Ret)

if __name__ == "__main__":
    main()