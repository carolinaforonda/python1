alunos = int(input('Digite a quantidade de alunos:'))
monitores = int(input('Digite a quantidade de monitores:'))
convidados = int(input('Digite a quantidade de convidados:'))

total = alunos + monitores + convidados

if total < 100:
 print('Tem ingresso disponivel')
else:
 print('Ingressos esgotados')

if convidados < 20 :
 print('Tem menos de 20 convidados')
else:
 print('Tem mais de 20 convidados')
