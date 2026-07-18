numero_escolhido = int(input("Digite um número: "))
print("A tabuada desse número é:")

contador = 1
while contador <= 10:
    print(f"{numero_escolhido} x {contador} = {numero_escolhido * contador}")
    contador += 1