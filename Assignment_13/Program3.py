# 3 Write a program which accepts  one number and checks whether it is perfect number or not

def main():
     
     no=int(input("Enter the Number:"))

     sum = 0

     for i in range(1,no):
          if no % i == 0:
               sum = sum + i

     if sum == no:
          print("Perfect Number")

     else:
          print("Not Perfect Number")

if __name__=="__main__":
    main()    
