import random
lista = ["PYTHON", "LINGUAGEM", "PROGRAMACAO", "FACULDADE"] #lista de nomes do jogo da forca
palavra_secreta = random.choice(lista) #escolhe um nome da lista aleatoriamente

letras_descobertas = ['_'] * len(palavra_secreta) #antes que as letras sejam realmente descobertas temos os _ para termos uma proximidade com o jogo real
print(letras_descobertas)

erros = set() #conjunto onde os erros serão armazenadas
letras_usadas = set() #letras que o usuário lançou em conjunto para garantir a unicidade
max_tentativas = 6 #completa o corpo e o jogador perde

while True: #para termos uma repetição até um determinado momento
    letra = input('Digite uma letra: ').upper()#pede uma letra ao jogador e a transforma em letra maiuscula

    if len(letra) != 1: #se o usuario colocar mais de uma letra o sistema não aceita
        print("Digite apenas uma letra!")
        continue

    if not letra.isalpha(): #se o usuario não colocar letra o sistema não aceita
        print("Digite apenas letras!")
        continue

    if letra in letras_usadas: #se a letra já tiver sido usada o sistema não aceitacela novamente
        print("Você já digitou essa letra.")
        continue

    letras_usadas.add(letra)

    if letra in palavra_secreta:
        print(f'A Letra {letra} está na palavra')#quando o jogador acerta
        for i, char in enumerate(palavra_secreta): #o i significa indice e o char, caractere, o enumerate ele da o valor e o indice
            if char == letra: #aqui é se o caractere está na palavra
                letras_descobertas[i] = letra #aqui modifica o _ para a letra escolhida corretamente   

    else:
        print(f'A letra {letra} não está na palavra.') #mostra se o jogador errar a letra da palavra 
        erros.add(letra) #adiciona a letra na lista de letras erradas

    print('Palavra:', " ".join(letras_descobertas))
    print('Erros:', " ".join(sorted(erros)))
    print(f'Tentativas restantes: {max_tentativas - len(erros)}')

    if "_" not in letras_descobertas: #o sistema verifica se não existem mais _ na palavra escolhida, indicando vitória do jogador
        print(f'Parabéns! Você acertou a palavra: {palavra_secreta}')
        break

    if len(erros) >= max_tentativas: #o sistema ve se voce passou do maximo de tentativas e mostra derrota
        print('Você perdeu!')
        print(f'A palavra era: {palavra_secreta}')
        break