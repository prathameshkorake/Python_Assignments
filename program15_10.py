CheckEven = lambda No:(No % 2 == 0)


def main():
  # Data = [1,2,3,4,5,6]
  # print("Input Data : ", Data)
  print("Enter the size of list : ")
  size= int(input())
  Data =[] 

  for i in  range(size):
    NO = int(input("Enter the number : "))
    Data.append(NO)

  print("Input Data : ", Data)
  
  fData = list(filter(CheckEven,Data))

  print("Even numbers :", fData)
  print("Count of even numbers :", len(fData))
  
if __name__ =="__main__":
  main()

