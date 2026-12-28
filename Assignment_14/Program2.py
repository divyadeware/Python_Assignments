# 2 Write a lambda function which accepts one number and returns cube of that number

Cube = lambda value1: (value1 **3)

def main():

 no1=int(input("Enter the number:"))
 print("Square is:",Cube(no1))


if __name__=="__main__":
    main()