# 7 Write a lambda function using filter()which accepts a list of strings and returns a list of string having lenght greater than 5

String  = lambda a : len(a) > 5

def main():
 data = ['apple','banana','kiwi','orange','mango']

 data=list(filter(String,data))
 print("String are :",data)

if __name__=="__main__":
    main()
