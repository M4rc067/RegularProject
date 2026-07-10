"""
Complete a função factorial(n) para calcular e devolver o factorial de n.
Use uma instrução de repetição for ou while.
Recorde que n! = 1*2*3*...*n, para n>=1, e 0! = 1, por definição.
A função só aceita argumentos inteiros não negativos.
"""

def factorial(n):
   assert isinstance(n, int), "n should be an int"
   assert n >= 0            , "n should not be negative"
   res=1
   # Complete aqui
   for i in range(1,n+1,1):
      res=res*i
   return(res)


def main():
    print(factorial(0))
    print(factorial(1))
    print(factorial(2))
    print(factorial(5))
    print(factorial(10))
    print(factorial(20))


main()