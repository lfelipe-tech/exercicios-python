saudacao = 'Bem vindo ao jogo de operações'
print(saudacao.center(53))

while True:
    numero_1 = float(input("Digite um número: \n"))
    numero_2 = float(input("Digite outro número: \n"))

    operacao = int(input('Escolha a operação: \n [1] Somar \n [2] Multiplicar \n [3] Maior \n [4] Novos números \n [5] Sair do programa \n'))

    if operacao == 1:
        soma = numero_1 + numero_2
        print(f'O resultado da soma é {soma}')
    
    elif operacao == 2:
        multiplicação = numero_1 * numero_2
        print(f'A multiplicação desses dois números é {multiplicação}')

    elif operacao == 3:
        maior = max(numero_1, numero_2)
        print(f"O maior número é o {maior}.")

    elif operacao == 4:
        print('Belezaa! Digite outros números ai paizão.')
        continue

    elif operacao == 5:
        break
    
    else:
        print('Esse número não está no menu zezão!')