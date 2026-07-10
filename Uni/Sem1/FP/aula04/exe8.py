def leitura():
    entrada = input("Introduza um número: ")
    soma=0
    cont=0
    while entrada!="":
        soma+=float(entrada)
        cont+=1
        entrada=input("Introduza um número: ")
    print("A mádia é {:.3f}".format(soma/cont))


def main():
    leitura()


main()