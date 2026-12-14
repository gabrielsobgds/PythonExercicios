numero_1 = float(input('Digite 1° número: '))
numero_2 = float(input('Digite 2° número: '))
numero_3 = float(input('Digite 3° número: '))
maior = numero_1
if numero_2 > maior:
    maior = numero_2
if numero_3 > maior:
    maior = numero_3

menor = numero_1
if numero_2 < menor:
    menor = numero_2
if numero_3 < menor:
    menor = numero_3
print(f'O maior número é {maior}')
print(f'O menor número é {menor}')