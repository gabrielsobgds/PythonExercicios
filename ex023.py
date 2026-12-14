numero = int(input('Digite um número entre 0 a 9999: '))
milhar = numero % 10
dezenas = numero // 10 % 10
centenas = numero // 100 % 10
unidades = numero // 1000 % 10
print(f'milhar: {milhar}')
print(f'dezenas: {dezenas}')
print(f'centenas: {centenas}')
print(f'unidades: {unidades}')