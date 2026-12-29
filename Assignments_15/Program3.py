# 3 Write a lambda function using filter()which accepts a list of numbers and returns list of even  number

Odd = lambda no : (no %2 != 0)

def main():
 data = [1,2,3,4,5,6,7,8,9,10]

 data=list(filter(Odd,data))
 print("Odd numbers are:",data)

if __name__=="__main__":
    main()
