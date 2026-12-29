# ---------------------------------------------------------
# Author      : Aaditi ManojKumar Varma
# Description : Write lambda function using filter() which accepts
#               list of numbers and returns list of numbers divisible by both 3 and 5.
#
# Function    : DivisibleData()
#
# Input       : (15,20,30,45,50,60)
# Output      : [15,30,45,60]
# ---------------------------------------------------------

DivisibleData = lambda No : (No % 3 == 0 and No % 5 == 0)

def main():

    A = input("Enter Numbers : ")

    Data = list(map(int, A.split()))

    print("Input data :",Data)

    FData = list(filter(DivisibleData, Data))

    print("Numbers divisible by both 3 and 5 :",FData)

if __name__ == "__main__":
    main()