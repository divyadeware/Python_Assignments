# 1 Write a program which accepts  one number and prints multilication table of that number

def main():

    no = int(input("Enter a number:"))

    for i in range(1,11):
        print(no * i)

if __name__=="__main__":
    main()        
