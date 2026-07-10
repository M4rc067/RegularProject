def Fibona(n):
    F0=0
    F1=1
    for i in range(2,n+1,1):
        F=F0+F1
        F0=F1
        F1=F
    return F

def main():
    print(Fibona(10))
    print(Fibona(15))
    print(Fibona(20))
    print(Fibona(25))
    print(Fibona(30))
    print(Fibona(35))
    
main()