# 5 Write a program which accepts  one number and checks whether it is divisible by 3 and 5

def Divisible(num):

    if num % 3== 0 and num % 5==0:
        print("Divisible by 3 and 5")
    else:
         print(" Not Divisible by 3 and 5")

def main():

    no= int(input("Enter a Number:"))

    Divisible(no)

if __name__=="__main__":
    main()        
