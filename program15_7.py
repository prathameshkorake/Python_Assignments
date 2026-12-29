greater = lambda value:len(value) > 5


def main():

  Data = ["python","java","computer","demo "]
  print("Input Data : ", Data)
  
  fData = list(filter(greater,Data))
  
  print("Data After Filter :", fData)
  
if __name__ =="__main__":
  main()

