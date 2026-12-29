# ---------------------------------------------------------
# Author      : Aaditi ManojKumar Varma
# Description : Write lambda function using filter() which accepts
#               list of numbers and returns count of even numbers.
#
# Function    : CountEven()
#
# Input       : (11 2 3 4 6 7)
# Output      : 3
# ---------------------------------------------------------

CountEven = lambda No : No % 2 == 0

def main():

    A = input("Enter Numbers : ")

    Data = list(map(int, A.split()))

    print("Input data :",Data)

    FData = list(filter(CountEven, Data))

    print("Even numbers are :",FData)

    print("Count of even numbers :",len(FData))

if __name__ == "__main__":
    main()