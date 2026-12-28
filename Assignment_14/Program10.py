# 10 Write a lambda function which accepts three number and return largest number

LargestNo = lambda no1 , no2, no3: max(no1,no2,no3)

def main():

 value1=int(input("Enter 1st number:"))
 value2=int(input("Enter 2nd number:"))
 value3=int(input("Enter 3rd number:"))

 
 print("largest number is:",LargestNo(value1,value2,value3))

if __name__=="__main__":
    main()