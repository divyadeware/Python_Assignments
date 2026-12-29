# 1 Write a lambda function using map()which accepts a list of numbers and returns list of square of each number

Square = lambda no : (no **2)

def main():
 data = [1,2,3,4,5,6,7,8,9,10 ]

 data=list(map(Square,data))
 print("Square is:",data)

if __name__=="__main__":
    main()
