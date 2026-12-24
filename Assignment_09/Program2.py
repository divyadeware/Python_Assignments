# 2 Write a program which contains one function ChkGreater() that accepts two numbers and print the greater number

def ChkGreater(Value1,Value2):

    if Value1 > Value2:
        print(Value1, "is Greater")
    else:
        print(Value2, "is Greater")


def main():
    no1=int(input("Enter 1st Number:"))
    no2=int(input("Enter 2nd Number:"))

    ChkGreater(no1,no2)


if __name__=="__main__":
    main()        
