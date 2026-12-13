from random import sample
aluno_1 = str(input('Primeiro aluno: '))
aluno_2 = str(input('Segundo aluno: '))
aluno_3 = str(input('Terceiro aluno: '))
aluno_4 = str(input('Quarto aluno: '))
aluno_5 = str(input('Quarto aluno: '))
alunos = [aluno_1, aluno_2, aluno_3, aluno_4, aluno_5]
print(sample(alunos, 5))