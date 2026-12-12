from math import cos, sin, tan, radians
angulo = float(input('Digite o ângulo que você deseja: '))
seno = sin(radians(angulo))
cosseno = cos(radians(angulo))
tangente = tan(radians(angulo))
print(f'O ângulo de {angulo} tem o Seno de {seno:.2f}')
print(f'O ângulo de {angulo} tem o Cosseno de {cosseno:.2f}')
print(f'O ângulo de {angulo} tem o Tangente de {tangente:.2f}')