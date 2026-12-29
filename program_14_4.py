Minimum = lambda X,Y : X if X < Y else Y

def main():
    Values1 = int(input("Enter the first nuber :"))
    Values2 = int(input("Enter the second number :"))

    result = Minimum(Values1,Values2)

    print("Minimum number is :",result)

if __name__ == "__main__":
    main()



# output :
# PS C:\Users\ADMIN\OneDrive\Desktop\Assingment_14> py program_14_4.py 
# Enter the first nuber :10
# Enter the second number :20
# Minimum number is : 10