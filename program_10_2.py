def main():
    No = int(input("Enter a number: "))
    Sum = 0

    for i in range(1, No + 1):
        Sum = Sum + i

    print("Sum is:", Sum)


if __name__ == "__main__":
    main()


# output :
# PS C:\Users\ADMIN\OneDrive\Desktop\python Assingment 9> py program_10_2.py
# Enter a number: 5
# Sum is: 15