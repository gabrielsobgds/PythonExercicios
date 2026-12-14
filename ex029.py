velocidade = int(input('Digite sua velocidade: '))
multa = (velocidade - 80) * 7
if velocidade <= 80:
    print('Boa Viagem!')
else:
    print('Você foi multado')
    print(multa)