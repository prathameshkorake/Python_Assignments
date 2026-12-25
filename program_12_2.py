def Factors(No):
    for i in range(1,No +1):
        if No % i == 0:
            print(i)


No = int(input("Enter the number : "))
Factors(No)


# output :
# PS C:\Users\ADMIN\OneDrive\Desktop\python Assingment 9> py program_12_2.py
# Enter the number : 12
# 1
# 2
# 3
# 4
# 6
# 12