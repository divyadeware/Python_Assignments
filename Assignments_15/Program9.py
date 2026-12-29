#  9 Write a lambda function using reduce()which accepts a list of numbers and returns product of all elements

import functools

Product = lambda no1,no2:(no1*no2)

def main():
 data = [10,20,30,40,50]

 data=functools.reduce(Product,data)
 print("Product of number is:",data)

if __name__=="__main__":
    main()
