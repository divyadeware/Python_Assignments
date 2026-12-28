# 4 Write a lambda function which accepts two number and returns minimum number

Minimum = lambda no1,no2:  no1 if no1 <= no2 else no2

def main():

 value1=int(input("Enter 1st number:"))
 value2=int(input("Enter 2nd number:"))

 print("Minimum no is:",Minimum(value1,value2))

if __name__=="__main__":
    main()