# ---------------------------------------------------------
# Author      : Aaditi ManojKumar Varma
# Description : Write lambda function using reduce which accepts
#               list of numbers and returns addition of all elements.

# Function    : AdditionList()
#
# Input       : (1,2,3,4)
# Output      : 10
# ---------------------------------------------------------

from functools import reduce

AdditionList = lambda No1,No2 : No1 + No2

def main():

    A = input("Enter Numbers : ")

    Data = list(map(int, A.split()))

    print("Input data :",Data)

    RData = reduce(AdditionList, Data)

    print("Addition of all elements :",RData)


if __name__ == "__main__":
    main()