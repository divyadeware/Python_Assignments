# 3 Write a program which accepts  one number and prints sum of digits 

def main():
     
     no=int(input("Enter the Number:"))

     sum=0

     while no > 0:
         digit = no % 10
         sum = sum + digit
         no = no // 10

     print("Sum of digit",sum)      

if __name__=="__main__":
    main()    
