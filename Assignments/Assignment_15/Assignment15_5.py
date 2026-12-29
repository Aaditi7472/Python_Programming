# ---------------------------------------------------------
# Author      : Aaditi ManojKumar Varma
# Description : Write lambda function using reduce which accepts
#               list of numbers and returns maximum elements.

# Function    : MaximumList()
#
# Input       : (1,2,3,4)
# Output      : 4
# ---------------------------------------------------------

from functools import reduce

MaximumList = lambda No1,No2 : max(No1,No2)

def main():

    A = input("Enter Numbers : ")

    Data = list(map(int, A.split()))

    print("Input data :",Data)

    RData = reduce(MaximumList, Data)

    print("Maximum number from all elements:",RData)


if __name__ == "__main__":
    main()