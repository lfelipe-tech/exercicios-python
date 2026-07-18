from random import randint

titulo = "------ JOGO DE ADIVINHAÇÃ0 ------"

print(titulo.center(50))

print('O computador irá pensar em um número de 0 a 10')

numero_computador = randint(0, 10)
numero = None
tentativas = 0

while numero_computador != numero:
    numero = int(input('Qual número ele pensou? \n'))
    if numero > 10:
        print('É entre 0 e 10, doidinho(a)!')
    elif numero > numero_computador:
        print("Dica: É Menor.")
    elif numero < numero_computador:
        print("Dica: É Maior")
    tentativas = tentativas + 1

print(f"Você tentou {tentativas} vezes.")