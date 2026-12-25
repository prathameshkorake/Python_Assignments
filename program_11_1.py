No = int(input("Enter the number :"))

i = 2
if No < 2:
    print("Number is Not prime")
else:
    while i < No:
        if No % i == 0:
            print("It is not prime number")
            break
        i = i + 1
    else:
        print("It is prime number")

# output :
# PS C:\Users\ADMIN\OneDrive\Desktop\python Assingment 9> py program_11_1.py
# Enter the number :11
# It is prime number