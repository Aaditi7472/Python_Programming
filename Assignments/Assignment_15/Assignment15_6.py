# ---------------------------------------------------------
# Author      : Aaditi ManojKumar Varma
# Description : Write lambda function using reduce which accepts
#               list of numbers and returns minimum element.

# Function    : MinimumList()
#
# Input       : (1,2,3,4)
# Output      : 1
# ---------------------------------------------------------

from functools import reduce

MinimumList = lambda No1,No2 : min(No1,No2)

def main():

    A = input("Enter Numbers : ")

    Data = list(map(int, A.split()))

    print("Input data :",Data)

    RData = reduce(MinimumList, Data)

    print("Minimum number from all elements:",RData)


if __name__ == "__main__":
    main()