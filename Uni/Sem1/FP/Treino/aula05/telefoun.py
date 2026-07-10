def telefones():
    tel=[]
    namel=[]
    n=int(input("Quantas pessoas têm telefone?"))
    for i in range(n):
        print("Pessoa",i+1)
        namel.append(input(""))
    
    for i in range(n):
        print("Número de telefone do/a",namel[i])
        namel.append(int(input("")))
        
def tel2name():
    

print(telefones())