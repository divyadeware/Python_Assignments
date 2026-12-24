# 3 Write a program which accepts  one number and prints factorial of that  numbers

def main():

    no = int(input("Enter a number:"))
    fact = 1

    for i in range(1,no + 1):
        fact= fact * i

    print("factorial is  :",fact)


if __name__=="__main__":
    main()    
