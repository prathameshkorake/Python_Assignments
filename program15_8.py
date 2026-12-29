divisible = lambda No: No % 3 == 0 and No % 5 == 0


def main():
  # Data = [11,12,15,35,45,23,54,30]
  # print("Input Data : ", Data)
  print("Enter the size of list: ")
  size = int(input())
  Data = []
  
  for i in range(size):
    No =int(input("Enter the number :"))
    Data.append(No)
  
  print("Input Data : ", Data)
    
  
  
  fData = list(filter(divisible,Data))
  
  print("Data After Filter :", fData)
  
if __name__ =="__main__":
  main()

