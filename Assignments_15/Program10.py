# 10 Write a lambda function using filter()which accepts a list of numbers and returns the count of even number

Even = lambda no : (no %2 == 0)

def main():
 data = [12,34,55,18,20,33,56,89,0,23]

 data=len(list(filter(Even,data)))
 print(" Count of Even numbers are:",data)

if __name__=="__main__":
    main()
