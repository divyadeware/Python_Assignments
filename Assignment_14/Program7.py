# 7 Write a lambda function which accepts one number and returns True if number is divisible by 5

Divisible = lambda no1:(no1 % 5==0)

def main():

 value1=int(input("Enter the number:"))

 
 print("Number is:",Divisible(value1))

if __name__=="__main__":
    main()