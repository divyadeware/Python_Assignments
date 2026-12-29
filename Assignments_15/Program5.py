#  5 Write a lambda function using reduce()which accepts a list of numbers and returns Maximum elements

import functools

Maximum = lambda no1,no2:max (no1,no2)

def main():
 data = [100,77,89,90,10]

 data=functools.reduce(Maximum,data)
 print("Maximum number is:",data)

if __name__=="__main__":
    main()
