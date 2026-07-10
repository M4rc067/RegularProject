def countDigits(str):
   count=0
   for i in str:
      if i.isdigit():
         count+=1
   return count

def main():
    print(countDigits("23 mil 456"))
    print(countDigits("23.49km"))
    print(countDigits("nada"))

main()