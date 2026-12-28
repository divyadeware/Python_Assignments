# 6 Write a lambda function which accepts one number and returns True if number is odd otherwise Flase

Odd = lambda no1:(no1 %2 !=0)

def main():

 value1=int(input("Enter the number:"))

 
 print("Odd Number is:",Odd(value1))

if __name__=="__main__":
    main()