a=int(input("Qual o número de andares? "))
m=int(input("Qual o número de pessoas por andar? "))
altura=3
velocidade=1
distancia=365*2*altura*m*2*(1+a)/2*a
tempo=distancia/velocidade
print("A distancia é {:.2f} km e o tempo de serviço é {:.2f} horas".format(distancia/1000,tempo/1000))
print(tempo)
print(distancia)