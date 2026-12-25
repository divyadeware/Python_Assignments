#  5  Write a program which accepts  one number and prints that many numbers in reversed order

def main():

    no = int(input("Enter a number:"))

    for i in range(no, 0 ,-1):
            print(i)

if __name__=="__main__":
    main()    
