from functools import reduce
product = lambda No1,No2 :No1*No2
  

def main():
  print("Enter the size of list: ")
  size = int(input())
  Data = []

  for i in range(size):
    No =int(input("Enter the number :"))
    Data.append(No)

  print("Input Data : ", Data)
  
  RDdata = reduce(product,Data)

  print("Data After Reduce ", RDdata)

if __name__ =="__main__":
  main()

