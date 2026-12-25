# Author : Aaditi ManojKumar Varma
# Description : Program to calculate area of circle.
# Function : AreaCircle()
# Input : 5
# Output : 78.5

def AreaCircle(iRadius):
    fArea = 3.14 * iRadius * iRadius
    print("Area of Circle :", fArea)


def main():
    print("Enter radius : ")
    iRadius = int(input())

    AreaCircle(iRadius)


if __name__ == "__main__":
    main()