import math
numero = int(input('Digite um número: '))

raiz = math.sqrt(numero)
conversao = int(raiz)

n = conversao + 1

eh_primo = True

for i in range(2, n):
    if numero % i == 0:
        eh_primo = False
        break

if eh_primo == True:
    print("O número é primo")
else:
    print("O número não é primo")
    
