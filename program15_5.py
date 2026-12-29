from functools import reduce
Maximum  = lambda A,B :A if A > B else B
  

def main():
  print("Enter the size of list: ")
  size = int(input())
  Data = []

  for i in range(size):
    No =int(input("Enter the number :"))
    Data.append(No)

  print("Input Data : ", Data)
  
  RDdata = reduce(Maximum,Data)

  print("Data After Reduce ", RDdata)

if __name__ =="__main__":
  main()

