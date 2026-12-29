# ---------------------------------------------------------
# Author      : Aaditi ManojKumar Varma
# Description : Write lambda function using filter() which accepts
#               list of numbers and returns list of even numbers.
#
# Function    : EvenList()
#
# Input       : (1,2,3,4,5,6)
# Output      : [2,4,6]
# ---------------------------------------------------------

EvenList = lambda No : (No % 2 == 0)

def main():

    A = input("Enter Numbers : ")

    Data = list(map(int, A.split()))

    print("Input data :",Data)

    FData = list(filter(EvenList,Data))

    print("Data after filter :",FData)

if __name__ == "__main__":
    main()