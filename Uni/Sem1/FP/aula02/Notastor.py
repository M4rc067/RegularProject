CTP=float(input("Qual o CTP?" ))
CP=float(input("Qual o CP?" ))
NF=.3*ctp+.7*cp
if CP<6.5 or CTP<6.5:
    NF=66
    print("Nota final = {}".format(NF))
else:
    print("Nota final = {}".format(round(NF,0)))

if NF<9.5 or NF==66:
    NF=RNM
    print("Reprovado: código 66")
    CTPR=float(input("Qual o ATPR? "))
    CPR=float(input("Qual o APR? "))
    NF=.3*max(CTP,CTPR)+.7*max(CP,CPR)
    if CTPR<6.5 or CTPR<6.5:
        print("Reprovado: código 66")
    else:    
        print("Nota renovada é",NF)
