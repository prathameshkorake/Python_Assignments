def Perfect():
    num = int(input("Enter number: "))
    sum = 0

    for i in range(1, num):
        if num % i == 0:
            sum = sum + i

    if sum == num:
        print("Perfect number")
    else:
        print("Not a perfect number")

Perfect()


# output:
# PS C:\Users\ADMIN\OneDrive\Desktop\python Assingment 9> py program_13_3.py
# Enter number: 6
# Perfect number