ctp=float(input("Qual o CTP?" ))
cp=float(input("Qual o CP?" ))
if cp<6.5 or ctp<6.5:
    NF=RNM
    print("Reprovado: código 66")
    ATPR=float(input("Qual o ATPR? "))
    APR=float(input("Qual o APR? "))
    NF=.3*max(CTP,ATPR)+.7*max(CP,APR)
    if ATPR<6.5 or ATPR<6.5:
        print("Reprovado: código 66")
    else:    
        print("Nota renovada é",NF)
else:
    NF=.3*CTP+.7*CP
    print("Nota final é",NF)

