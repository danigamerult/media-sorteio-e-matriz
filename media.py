while True:
    print("Menu:")
    print("1. Calcular média do aluno")
    print("2. Sair")
    
    escolha = input("Escolha uma opção (1 ou 2): ")

    if escolha == '1':
        nota1 = int(input("Digite a primeira nota: ")) #media
        nota2 = int(input("Digite a segunda nota: "))
        nota3 = int(input("Digite a terceira nota: "))

        media = (nota1 + nota2 + nota3) / 3 

        print("A média é:", media)

        
    elif escolha == '2':
                              print("Saindo...")
    break
else:
        print("Opção inválida. Tente novamente.")

import random #sorteio

alunos = ['João', 'Maria', 'Carlos', 'Ana', 'Pedro']
sorteado = random.choice(alunos)

print(f'Aluno: {sorteado}')


matriz = [ #matriz
    [7, 4, 3],
    [4, 5, 6],
    [7, 8, 9]
]

for linha in matriz:
    print(linha)





