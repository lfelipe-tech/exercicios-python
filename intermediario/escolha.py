while True:
    numero_escolhido = int(input('Escolha um número inteiro: '))
    metodo = int(input('Qual será a base de conversão?\n 1 - Binário\n 2 - Octal\n 3 - Hexadecimal\n 4 - Parar\n '))


    if metodo == 1:
        print(bin(numero_escolhido))

    elif metodo == 2:
        print(oct(numero_escolhido))

    elif metodo == 3:
        print(hex(numero_escolhido))

    else:
        break

    


