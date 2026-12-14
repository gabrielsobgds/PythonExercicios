a = int(input('1° comprimento: '))
b = int(input('2° comprimento: '))
c = int(input('3° comprimento: '))
if a < b + c and b < a + c and c < a + b:
    print('Forma um Triângulo')
else:
    print('Não forma um Triângulo')