primeiro_numero = float(input("Primeiro número:"))
segundo_numero = float(input("Segundo número:"))
operacao = input("Operação:")

if operacao == "+":
    resultado = primeiro_numero + segundo_numero
    
elif operacao == "-":
    resultado = primeiro_numero - segundo_numero
    
elif operacao == "*":
    resultado = primeiro_numero * segundo_numero
    
elif operacao == "/":
    if segundo_numero != 0:
        resultado = primeiro_numero / segundo_numero
    else:
        print("Erro: Divisão por zero")
elif operacao == "//":
    resultado = primeiro_numero // segundo_numero
    
elif operacao == "**":
    resultado = primeiro_numero ** segundo_numero
   
elif operacao == "%":
    resultado = primeiro_numero % segundo_numero
    
else:
    print("Operação inválida")
print("Resultado:", resultado)
