def check(No):
    if No % 3 == 0 and No % 5 == 0:
        print("Number is divisible by 3 and 5")
    else:
        print("Number is not divisible by 3 and 5")

def main():
    Num = int(input("Enter the number : "))
    check(Num)

if __name__ == "__main__":
    main()

# output :
# PS C:\Users\ADMIN\OneDrive\Desktop\python Assingment 9> py program_9_5.py
# Enter the number : 15
# Number is divisible by 3 and 5

