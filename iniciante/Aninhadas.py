valor_da_casa = float(input("Qual o preço da casa? "))
salario = float(input("Qual é o seu salário? "))
parcelas_da_casa = int(input("Em quantas vezes? "))

valor_das_prestacoes = valor_da_casa / parcelas_da_casa 
#Pega o valor total da casa e divide pelo numero de parcelas para saber o valor de cada parcela

porcentagem_do_salario =  salario * 0.3

valor = print(f'Valor do imóvel: {valor_da_casa}\n Salário: R${salario}\n Número de prestações: {parcelas_da_casa}\n Valor das prestações: R${valor_das_prestacoes:.2f}')


if valor_das_prestacoes > porcentagem_do_salario:
    print("Empréstimo negado!\n Salário insuficiente. ")
else:
    print("Empréstimo Aprovado!\n Uma ótima escolha. Muito obrigado de comprar conosco!")


