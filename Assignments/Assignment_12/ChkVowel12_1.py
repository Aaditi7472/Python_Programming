# Author : Aaditi ManojKumar Varma
# Description : Program to check whether a character is vowel or consonant.
# Function : ChkVowel()
# Input : a
# Output : Vowel

def ChkVowel(cValue):
    if(cValue in 'aeiouAEIOU'):
        print("Vowel")
    else:
        print("Consonant")


def main():
    print("Enter a character : ")
    cValue = input()

    ChkVowel(cValue)


if __name__ == "__main__":
    main()