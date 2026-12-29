Square = lambda data: data * data



def main():
  print("Enter the size of list : ")
  size= int(input())
  Data =[] 
  
  for i in  range(size):
      NO = int(input("Enter the number : "))
      Data.append(NO)
  
  print("Input Data : ", Data)
  
  mData = list(map(Square,Data))

  print("Data after map :", mData)


if __name__ =="__main__":
  main()