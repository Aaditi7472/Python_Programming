# ---------------------------------------------------------
# Author      : Aaditi ManojKumar Varma
# Description : Write lambda function using map() which accepts
#               list of number and returns list of squares of each number
# Function    : SquareList()
#
# Input       : (1,2,3)
# Output      : (1,4,9)
# ---------------------------------------------------------

SquareList = lambda Data : list(map(lambda no : no * no , Data))
 
def main():

    A = input("Enter Numbers : ")

    Data = list(map(int, A.split()))

    Ans = SquareList(Data)

    print("Square of each number is :",Ans)

if __name__ == "__main__":
    main()
