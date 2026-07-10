def isDef(n):
    i=1
    l=[]
    y=0
    assert n>0
    while i<n:
        if n%i==0:
            l.append(i)
            y=y+i
        i=i+1
    print(l)
    print("A soma é:")
    return y

def main():
    x=int(input("Um numero fdds "))
    n=isDef(x)
    print(n)

main()