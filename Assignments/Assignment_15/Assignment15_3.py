# ---------------------------------------------------------
# Author      : Aaditi ManojKumar Varma
# Description : Write lambda function using filter() which accepts
#               list of numbers and returns list of odd numbers.
#
# Function    : OddList()
#
# Input       : (1,2,3,4,5,6)
# Output      : [1,3,5]
# ---------------------------------------------------------

OddList = lambda No : (No % 2 != 0)

def main():

    A = input("Enter Numbers : ")

    Data = list(map(int, A.split()))

    print("Input data :",Data)

    FData = list(filter(OddList,Data))

    print("Data after filter :",FData)

if __name__ == "__main__":
    main()