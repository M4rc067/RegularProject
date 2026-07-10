# Complete o programa!

# a)
def loadFile(fname, lst):
    with open(fname,"r") as f:
        f.readline()
        for line in f:
            columns = line.strip().split("\t")
            student=(int(columns[0]), columns[1], float(columns[5]),float(columns[6]),float(columns[7]))
            lst.append(student)
            
# b) Crie a função notaFinal aqui...
def notaFinal(student):
    return sum(student[2:5])/3

# c) Crie a função printPauta aqui...
def printPauta(lst):
    print("{:<10s} {:^60s} {:10s}".format("NUMBER","NAME","FINAL MARK"))
    for student in lst:
        print("{:<10d} {:^60s} {:10.1f}".format(student[0],student[1],notaFinal(student) ))

# d)
def main():
    lst = []
    # ler os ficheiros
    loadFile("school1.csv", lst)
    loadFile("school2.csv", lst)
    loadFile("school3.csv", lst)
    print(lst)
    # ordenar a lista
    lst.sort()
    
    # mostrar a pauta
    printPauta(lst)


# Call main function
if __name__ == "__main__":
    main()


