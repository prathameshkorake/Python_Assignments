Max = lambda X,Y,Z : X if X > Y and X > Z else (Y if Y > Z else Z)

def main():
    Values1 = int(input("Entre the first Number :"))
    Values2 = int(input("Entre the second number :"))
    Values3 = int(input("Enter the third number :"))

    result = Max(Values1,Values2,Values3)

    print("The Maximum  number  is :",result)

if __name__ == "__main__":
    main()


#output :
# PS C:\Users\ADMIN\OneDrive\Desktop\Assingment_14> py program_14_10.py 
# Entre the first Number :3
# Entre the second number :5
# Enter the third number :7
# The Maximum  number  is : 7