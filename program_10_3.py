def main():
    No = int(input("Enter a number: "))
    Fact = 1

    for i in range(1, No + 1):
        Fact = Fact * i

    print("Factorial is:", Fact)


if __name__ == "__main__":
    main()

    
# output :
# S C:\Users\ADMIN\OneDrive\Desktop\python Assingment 9> py program_10_3.py
# Enter a number: 5
# Factorial is: 120