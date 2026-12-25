# 4 Write a program which accepts one number and prints binary equivalent

def main():

    no = int(input("Enter a Number:"))
    binary = 0
    i = 1

    while no > 0:
        rem = no % 2
        binary = binary +rem * i
        no = no // 2
        i = i * 10

    print("Binary :",binary)
   
if __name__=="__main__":
    main()        
