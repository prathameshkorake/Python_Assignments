Checkodd = lambda No:(No % 2 != 0)


def main():
  print("Enter the size of list : ")
  size= int(input())
  Data =[] 
  
  for i in  range(size):
      NO = int(input("Enter the number : "))
      Data.append(NO)
  
  print("Input Data : ", Data)
  fData = list(filter(Checkodd,Data))
  
  print("Data After Filter :", fData)
  
if __name__ =="__main__":
  main()

