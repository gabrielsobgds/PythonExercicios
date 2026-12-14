distancia = int(input('Qual é a distância da viagem em KM: '))
if distancia <= 200:
    print(distancia * 0.50)
else:
    print(distancia * 0.45)