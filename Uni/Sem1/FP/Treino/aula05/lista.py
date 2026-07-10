def inputfloatlist():
    l=[]
    n=input("Numero para adicionar:")
    while n != "":
        n=float(n)
        l.append(n)
        n=input("Numero para adicionar:")
    return l



inputfloatlist()