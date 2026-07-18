termo_um = int(input('Digite o primeiro termo: ')) # pede o número que vai iniciar a contagem

razao = int(input('Digite a razão: ')) # pede o número que vai ficar somando

atual = termo_um #atribuir o valor do primeiro número a variável -atual-

for i in range(10): #repete 10 vezes 
    print(atual) #Mostra o número atualizado
    atual = atual + razao #atualiza o número somando-o a razão.
    
    
