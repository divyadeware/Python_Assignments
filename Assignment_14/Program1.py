# 1 Write a lambda function which accepts one number and returns sqaure of that number

Square = lambda value1: (value1 **2)

def main():

 no1=int(input("Enter the number:"))
 print("Square is:",Square(no1))


if __name__=="__main__":
    main()
