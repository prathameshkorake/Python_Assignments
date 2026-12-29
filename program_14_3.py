Maximum = lambda X,Y : X if X > Y else Y

def main():
    Values1 = (int(input("Enter the number :")))
    VAlues2 = (int(input("Enter the number :")))

    result = Maximum(Values1,VAlues2)

    print("The Maximum number is :",result)

if __name__ == "__main__":
    main()

# output :
# PS C:\Users\ADMIN\OneDrive\Desktop\Assingment_14> py program_14_3.py 
# Enter the number :10
# Enter the number :20
# The Maximum number is : 20