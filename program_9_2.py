def CheckGreater(No1,No2):
    if No1 > No2:
        print("Greater number is :",No1)
    else:
        print("Greater number is :",No2)

def main():
    A = int(input("Enter the first number : "))
    B = int(input("Enter the second number :"))

    CheckGreater(A,B)

if __name__ == "__main__":
    main()


# output :
# PS C:\Users\ADMIN\OneDrive\Desktop\python Assingment 9> py program_9_2.py
# Enter the first number : 10
# Enter the second number :20
# Greater number is : 20


