# Author : Aaditi ManojKumar Varma
# Description : Program to calculate area of rectangle.
# Function : AreaRectangle()
# Input : 5 4
# Output : 20

def AreaRectangle(iLength, iWidth):
    iArea = iLength * iWidth
    print("Area of Rectangle :", iArea)


def main():
    print("Enter length : ")
    iLength = int(input())

    print("Enter width : ")
    iWidth = int(input())

    AreaRectangle(iLength, iWidth)


if __name__ == "__main__":
    main()