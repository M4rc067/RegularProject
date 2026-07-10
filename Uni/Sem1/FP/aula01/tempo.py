e=1
h=0
m=0
s=0
print("1)h/m/s-->segundos")
print("2)Segundos-->h/m/s")
dec=int(input())
while e==1:
    if dec ==1:
        h=int(input("h=?"))
        m=int(input("m=?"))
        s=int(input("s=?"))
        m=m+h*60
        s=s+m*60
        print("passaram",s,"segundos")
        exit()

    elif dec==2:

        s=int(input("s=?"))
        while s>=0:
            s=s-3600
            h=h+1
        s=s+3600
        while s>=0:
            s=s-60
            m=m+1
        s=s+60
        print("h =",h)
        print("m =",m)
        print("s =",s)
        exit()
        
    else:
        print("1 ou 2")