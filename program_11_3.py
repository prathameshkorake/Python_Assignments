def SumDigit(No):
    sum = 0

    while No > 0:
        Digit = No % 10
        sum = sum + Digit
        No = No//10
    return sum

def main():
    No = int(input("Enter the number : "))
    Ret = SumDigit(No)
    print("Sum of Digit is : ",Ret)

if __name__ == "__main__":
    main()


# output:
# PS C:\Users\ADMIN\OneDrive\Desktop\python Assingment 9> py program_11_3.py
# Enter the number : 123
# Sum of Digit is :  6