# 8 Write a lambda function using filter()which accepts a list of numbers and returns list of numbers divisible by both 3 and 5

Divisible = lambda no : (no %3 == 0 and no %5 == 0)

def main():
 data = [15,20,60,120,45,32,39,40,]

 data=(list(filter(Divisible,data)))
 print("Numbers are:",data)

if __name__=="__main__":
    main()
