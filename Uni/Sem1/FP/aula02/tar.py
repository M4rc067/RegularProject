s=int(input("Quantos segundos? "))
p=0.12
if s<61:
    print("preço é 0,12 $")
else:
    s=(s-60)
    s=s/5
    p=p+s*0.01
    print("Preço é {:.2f} $".format(p))