#  4 Write a lambda function using reduce()which accepts a list of numbers and returns addition of all elements

import functools

Addition = lambda no1 ,no2:(no1+no2)

def main():
 data = [1,2,3,4,5,6,7,8,9,10]

 data=functools.reduce(Addition,data)
 print("Addtion is:",data)

if __name__=="__main__":
    main()
