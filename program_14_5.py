checkeven = lambda X : True if (X % 2 == 0) else False

def main():
    Values = int(input("Enter the Number :"))
    result = checkeven(Values)

    print(result)

if __name__ == "__main__":
    main()


# output :
# PS C:\Users\ADMIN\OneDrive\Desktop\Assingment_14> py program_14_5.py 
# Enter the Number :4
# True
# PS C:\Users\ADMIN\OneDrive\Desktop\Assingment_14> py program_14_5.py 
# Enter the Number :7
# False