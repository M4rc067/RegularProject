ALTURA = 3.0  # Altura em metros de um andar
VIAGENS = 4   # Número de viagens diárias feitas por cada morador

def distanciaElevador(lst):
    d=0
    n=0
    for i in lst:
        d=d+ALTURA * VIAGENS * i * n
        n=n+1
    return d

def ler_moradores():
    i=1
    pisos=int(input("Quantos pisos? "))
    predio=[]
    while i<=pisos:
        predio.append(int(input("Quantos vivem no andar {}? ".format(i))))
        i=i+1
    print(predio)
    return predio

def main():
    # Numero de moradores em cada piso de um prédio:
    predio=ler_moradores()  # 4 moradores no piso 0, 2 no piso 1, ...
    
    # Calcular distância percorrida pelo elevador num dia
    m_por_dia = distanciaElevador(predio)

    # E a distância percorrida num ano
    km_por_ano = distanciaElevador(predio)*365/1000


    # Mostrar resultado
    print("No predio", predio)
    print("o elevador percorre", m_por_dia, "m por dia")
    print("ou seja,", km_por_ano, "km por ano") 


if __name__ == "__main__":
    main()

