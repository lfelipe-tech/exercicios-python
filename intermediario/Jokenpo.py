from random import randint
from time import sleep


print('===== Jokenpô =====')

jogador = int(input('Escolha entre: \n [ 0 ] Pedra \n [ 1 ] Papel \n [ 2 ] Tesoura\n '))

print('JO') 
sleep(1)
print('KEN')
sleep(1)
print('PO!!!')
sleep(1)

itens = ('Pedra', 'Papel', 'Tesoura')

computador = randint(0, 2)

print('-=' * 11)
jogada_computador = print("Computador jogou: {}".format(itens[computador]))

jogada_jogador = print("Jogador jogou: {}".format(itens[jogador]))
print('-=' * 11)

if computador == 0: #Pedra
    if jogador == 0:
        print("EMPATE!")
    elif jogador == 1:
        print("VITÓRIA DO JOGADOR")
    elif jogador == 2:
        print("VITÓRIA DO COMPUTADOR")

elif computador == 1: #Papel
    if jogador == 0:
        print("VITÓRIA DO COMPUTADOR")
    elif jogador == 1:
        print("EMPATE!")
    elif jogador == 2:
        print("VITÓRIA DO JOGADOR")

elif computador == 2: #Tesoura
    if jogador == 0:
        print("VITÓRIA DO JOGADOR")
    elif jogador == 1:
        print("VITÓRIA DO COMPUTADOR")
    elif jogador == 2:
        print("EMPATE!")

    

