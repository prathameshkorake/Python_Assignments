def Reverse(No):
    Rev = 0
    while No > 0:
        Digit = No % 10
        Rev = Rev * 10 + Digit
        No = No//10
    return Rev

def main():
    No = int(input("Enter the number : "))

    Ret = Reverse(No)
    print("Reverse Number is : ",Ret)

if __name__ == "__main__":
    main()


# output :
# PS C:\Users\ADMIN\OneDrive\Desktop\python Assingment 9> py program_11_4.py
# Enter the number : 123
# Reverse Number is :  321
 
