import json

arquivo = "gastos.json"

try:
    with open(arquivo, "r") as f:
        gastos = json.load(f)
except:
    gastos = []

gastos = []

while True:
    print ("Escolha uma opção:")
    print ("1 - Adicionar gastos")
    print ("2 - Listar Gastos")
    print ("3 - Ver total gasto")
    print ("4 - Sair")
    print ("                     ")

    opcao = int(input("Digite o número da opção: "))

    if opcao == 1:
        descricao = (input("Descrição do gasto: "))
        valor = float(input("Valor: "))
        categoria = (input("Categoria: "))

        gasto = {
            "descricao": descricao,
            "valor": valor,
            "categoria": categoria
        }

        gastos.append(gasto)

        with open(arquivo, "w") as f:
            json.dump(gastos, f)

        print("Gasto adicionado com sucesso!")
        print ("                              ")

    elif opcao == 2:
        if len(gastos) == 0:
            print("Não há gastos cadastrados.")
        else:
            for gasto in gastos:
                print (f"Descrição: {gasto['descricao']}")
                print (f"Valor: {gasto['valor']}")
                print (f"Categoria: {gasto['categoria']}") 
                print("----------------------")   
                print("                               ")

    elif opcao == 3:
        if len(gastos) == 0:
            print ("Você não possui gastos")
        else:
            total = 0
            for gasto in gastos:
                total = total + gasto ["valor"]

            print ("Seu total de gastos é de : R$ ",total)
            print ("                                     ")

    elif opcao == 4:
        print ("Saindo... Obrigada por utilizar nosso sistema")
        break

    else:
        print ("Opção inválida, tente novamente")
