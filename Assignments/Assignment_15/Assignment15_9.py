# ---------------------------------------------------------
# Author      : Aaditi ManojKumar Varma
# Description : Write lambda function using reduce() which accepts
#               list of numbers and returns product of all elements.
#
# Function    : ProductData()
#
# Input       : (11 2 3)
# Output      : 66
# ---------------------------------------------------------

from functools import reduce

ProductData = lambda No1,No2 : No1 * No2

def main():

    A = input("Enter Numbers : ")

    Data = list(map(int, A.split()))

    print("Input data :",Data)

    RData = reduce(ProductData, Data)

    print("Product of all elements :",RData)

if __name__ == "__main__":
    main()