# ---------------------------------------------------------
# Author      : Aaditi ManojKumar Varma
# Description : Write lambda function using filter() which accepts
#               list of strings and returns list of strings having length greater than 5.
#
# Function    : GreaterLengthList()
#
# Input       : (aaditi,isha,geeta,shruti,vedika,nia)
# Output      : [aaditi,shruti,vedika]
# ---------------------------------------------------------

GreaterLengthList = lambda StrData : len(StrData) > 5

def main():

    A = input("Enter strings : ")

    Data = A.split()

    print("Input data :",Data)

    FData = list(filter(GreaterLengthList, Data))

    print("Strings having length greater than 5 :",FData)

if __name__ == "__main__":
    main()