while True:
    print ("Escolha uma opção:")
    print ("1 - Adicionar gastos")
    print ("2 - Listar Gastos")
    print ("3 - Ver total gasto")
    print ("4 - Sair")

    opcao = int(input("Digite o número da opção: "))

    if opcao == 1:
        print ("Adicione o gasto: ")

    elif opcao == 2:
        print ("Seus gastos são: ")

    elif opcao == 3:
        print ("Seu total de gastos é de :")

    elif opcao == 4:
        print ("Saindo... Obrigada por utilizar nosso sistema")
        break

    else:
        print ("Opção inválida, tente novamente")
