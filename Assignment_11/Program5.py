# 5 Write a program which accepts  one number and checks whether it is palindrome or not

def main():
     
     no=int(input("Enter the Number:"))

     temp=no
     rev=0

     while no > 0:
          digit = no % 10
          rev = rev * 10 + digit
          no = no //10
          
     if temp == rev:
          print("Palindrome ")
     else:
          print("Not Palindrome")   


if __name__=="__main__":
    main()    
