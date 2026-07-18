estoque = [
    {"nome": "Macarrão", "quantidade": 20, "preco": 22.99},
    {"nome": "Batata palha", "quantidade": 36, "preco": 9.99},
    {"nome": "Sorvete", "quantidade": 10, "preco": 28.50}
] #escolhi lista de dicionários por ser mais fácil de visualizar e entender o seu conteúdo

opcao = 0

while opcao != 4:
    print("1 - Visualizar Estoque Atual")
    print("2 - Registrar Entrada de Produto")
    print("3 - Registrar Saída de Produto")
    print("4 - Sair do Sistema") #aqui cria o menu, dando a cada opção um numero e uma função especifica

    opcao = int(input("Escolha uma opção: ")) # pede que o usuario escolha uma opção
    
    if opcao == 1:
        for produto in estoque:
            print(produto) # Se o usuario escolhe a opção 1, o sistema lhe mostra todos os itens da lista(nome do produto, quantidade e preco)
    
    elif opcao == 2:
        nome = input("Qual o nome do produto? ")
        quantidade = int(input("Qual a quantidade? "))
        
        encontrado = False
        for produto in estoque: #procura produto na lista "estoque"
            if produto["nome"] == nome: # ve se o nome bate com o nome da lista
                produto["quantidade"] += quantidade # soma a quantidade da lista com o que o usuario quer adicionar
                print("Quantidade atualizada com sucesso!")
                encontrado = True

        if encontrado == False:
            print("Produto não encontrado") # Essa opção permite o usuario adicionar produtos ao estoque, mas só os que ja tem na lista.
                
    elif opcao == 3:
        nome = input("Qual o nome do produto? ")
        quantidade = int(input("Qual a quantidade? "))

        encontrado = False

        for produto in estoque:
            if produto["nome"] == nome:

                encontrado = True

                if quantidade > 0:

                    if quantidade <= produto["quantidade"]:
                        produto["quantidade"] -= quantidade
                        print("Temos no estoque! Quantidade atualizada com sucesso")

                    else:
                        print("Estoque insuficiente!")

        if encontrado == False:
            print("Produto não encontrado")
            
    encontrado = True 
    if encontrado == False:
        print("Produto não encontrado")
        


    elif opcao == 4:
        print("Sistema encerrado. Muito obrigado por usar nosso sistema!") #encerra o programa
        break


