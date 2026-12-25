def Binary():
    num = int(input("Enter the number: "))
    binary = ""

    while num > 0:
        rem = num % 2
        binary = str(rem) + binary
        num = num // 2

    print("Binary equivalent:", binary)

Binary()

# output:
# PS C:\Users\ADMIN\OneDrive\Desktop\python Assingment 9> py program_13_4.py
# Enter the number: 10
# Binary equivalent: 1010