
frase = str(input("Digite uma frase: "))

nova_frase = frase.replace(" ", "").upper() #troca os espaços por nada, fazendo com que fique tudo junto
#print(nova_frase)

palindromo = nova_frase[::-1]
print(palindromo)

if palindromo == nova_frase:
    print(f"A frase: {frase} é um palíndromo!")

else:
    print(f"A frase: {frase} não é um palíndromo.")