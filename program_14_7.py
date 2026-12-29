Divisible = lambda X : True if X % 5==0 else""

def main():
    Values = int(input("Enter the number :"))
    result = Divisible(Values)

    print(result)


if __name__  == "__main__":
    main()

# output :
# PS C:\Users\ADMIN\OneDrive\Desktop\Assingment_14> py program_14_7.py 
# Enter the number :25
# True