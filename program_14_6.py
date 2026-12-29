checkodd = lambda X : True if (X % 2!= 0) else False

def main():
    Values = int(input("Enter the Number :"))
    result = checkodd(Values)

    print(result)

if __name__ == "__main__":
    main()




# output :
# PS C:\Users\ADMIN\OneDrive\Desktop\Assingment_14> py program_14_6.py 
# Enter the Number :5
# True
# PS C:\Users\ADMIN\OneDrive\Desktop\Assingment_14> py program_14_6.py 
# Enter the Number :8
# False