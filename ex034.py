salario = float(input('Digite seu salário: R$'))
if salario > 1250:
    aumento_10 = salario + (salario * 0.10)
    print(f'Aumento de 10%, salário atual: R${aumento_10:.2f}')
else:
    aumento_15 = salario + (salario * 0.15)
    print(f'Aumento de 15%, salário atual: R${aumento_15:.2f}')