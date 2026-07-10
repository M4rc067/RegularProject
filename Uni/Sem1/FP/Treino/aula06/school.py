# Complete o programa!

# a)
def loadFile(fname, lst):
    with open(fname,"r") as f:
        f.readline()
        for line in f:
            columns line.strip().strip("\t")
    
# b) Crie a função notaFinal aqui...
def ...

# c) Crie a função printPauta aqui...
def ...

# d)
def main():
    lst = []
    # ler os ficheiros
    loadFile("school1.csv", lst)
    loadFile("school2.csv", lst)
    loadFile("school3.csv", lst)
    
    # ordenar a lista
    ...
    
    # mostrar a pauta
    ...


# Call main function
if __name__ == "__main__":
    main()


