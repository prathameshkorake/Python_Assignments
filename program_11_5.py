def CheckPalindrome(No):
    Temp = No
    Rev = 0

    while No > 0:
        Digit = No % 10
        Rev = Rev * 10 + Digit
        No = No//10
    return Temp == Rev
def main():
    No = int(input("Enter the number :"))

    Ret = CheckPalindrome(No)
    if Ret == True:
        print("Number is palindrome")
    else:
        print("Number is Not palindrome")

if __name__ == "__main__":
    main()

     
# output:
# PS C:\Users\ADMIN\OneDrive\Desktop\python Assingment 9> py program_11_5.py
# Enter the number :121
# Number is palindrome