# 4 Write a program which accepts  one number and prints reversed of that number

def main():
     
     no=int(input("Enter the Number:"))

     rev=0

     while no > 0:
          digit = no % 10
          rev= rev * 10 + digit
          no = no //10

     print("Reversed of digit",rev)      

if __name__=="__main__":
    main()    
