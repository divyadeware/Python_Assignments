# 1 Write a program which accepts length and width of rectangle and print area

def main():

    length = float(input("Enter the lenght of a rectangle:"))
    width = float(input("Enter the width of a rectangle:"))

    area = length * width

    print("Area of Rectangle",area)


if __name__=="__main__":
    main()        
