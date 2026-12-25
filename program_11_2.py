def CountDigit(No):
    Count = 0
    while No > 0:
        No =No//10
        Count = Count + 1
    return Count

def main():
    No = int(input("Enter the number : "))
    Ret = CountDigit(No)
    print("Count of digit : ",Ret)

if __name__ == "__main__":
    main()

# output :
# PS C:\Users\ADMIN\OneDrive\Desktop\python Assingment 9> py program_11_2.py
# Enter the number : 7521
# Count of digit :  4