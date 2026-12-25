# 1  Write a program which accepts  one Character and checks whether it is vowel or consonant

def main():
 
 char=(input("Enter the Character:"))

 if char in "a,e,i,o,u,A,E,I,O,U":
   print("Vowel")

 else:
   print("Consonant")

if __name__=="__main__":
  main()  
