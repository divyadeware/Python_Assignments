# 2 Write a program which accepts  one number and print sum of first N natural numbers

def main():

    no = int(input("Enter a number:"))
    sum = 0

    for i in range(1,no + 1):
        sum= sum+ i

    print("sum :",sum)


if __name__=="__main__":
    main()    
