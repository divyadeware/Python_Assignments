# 5 Write a lambda function which accepts one number and returns True if number is even otherwise Flase

Even = lambda no1:(no1 %2 == 0)

def main():

 value1=int(input("Enter the number:"))

 
 print(" Even Number is:",Even(value1))

if __name__=="__main__":
    main()