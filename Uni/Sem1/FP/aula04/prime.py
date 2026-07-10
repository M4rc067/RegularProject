def isPrime(n):
    i=2
    while i<n:
        if n%i==0:
            return True
        return False

def main():
    for i in range(1,101):
        print(i, isPrime(i))

main()