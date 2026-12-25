# 1 Write a program which accepts  one number and checks whether it is prime or not

def main():
     
     no=int(input("Enter the Number:"))

     count=0

     for i in range(1,no+1):
          
          if no % i==0:
           count = count + 1

     if count==2:
         print("Prime Number")

     else:
         print("Not a prime Number")
    

if __name__=="__main__":
    main()    
