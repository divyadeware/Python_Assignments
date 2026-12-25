# 2 Write a program which accepts  one number and prints count of digits in the number

def main():
     
     no=int(input("Enter the Number:"))

     counter=0

     while no > 0:
         no = no // 10
         counter=counter + 1

     print("count of digits:",counter)      

if __name__=="__main__":
    main()    
