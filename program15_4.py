from functools import reduce
Addition  = lambda A,B :(A+B)
  

def main():
  Data = [1,2,3,4,5,6,7,8,9,10,11]
  print("Input Data : ", Data)
  

  RDdata = reduce(Addition,Data)

  print("Data After Reduce ", RDdata)

if __name__ =="__main__":
  main()

