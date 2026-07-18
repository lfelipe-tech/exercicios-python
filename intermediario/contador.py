import datetime #importa a biblioteca de "tempo"

maiores = 0
menores = 0

hoje = datetime.date.today() #pega a data de hoje com o ano


ano = hoje.year #year é um atributo, não método, então não tem ()


for idade in range(0, 7):
    anos = int(input("Em qual ano você nasceu? \n"))

    conta = ano - anos #verifica a idade
    
    if conta >= 18: #verifica se a idade é maior ou igual a 18
        maiores = maiores + 1 #se é ela soma a variavel maiores 
        
    
    else: 
        menores = menores + 1 #soma a variavel de menor e printa
        
print(f'No total temos {maiores} pessoas de maior e {menores} pessoas de menor.')       





    