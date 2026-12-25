# Author : Aaditi ManojKumar Varma
# Description : Program to display grade according to marks.
# Function : DisplayGrade()
# Input : 80
# Output : Distinction

def DisplayGrade(iMarks):
    if(iMarks >= 75):
        print("Distinction")

    elif(iMarks >= 60):
        print("First Class")

    elif(iMarks >= 50):
        print("Second Class")

    else:
        print("Fail")


def main():
    print("Enter marks : ")
    iValue = int(input())

    DisplayGrade(iValue)


if __name__ == "__main__":
    main()