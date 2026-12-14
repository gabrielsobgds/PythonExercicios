from random import randint
numero = int(input("acerte o número que estou pensando: (0 a 5)" ))
numero_gerado = randint(0, 5)
print(numero_gerado)
if numero_gerado == numero:
    print(f'Parabens você acertou!')
else:
    print(f'Você errou, o numero era {numero_gerado}')