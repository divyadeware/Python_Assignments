# 2 Write a program which accepts  one number and prints its factors 

def main():

    no = int(input("Enter a number:"))
    

    for i in range(1,no + 1):
        if no % i ==0:
            print(i)

if __name__=="__main__":
    main()    
