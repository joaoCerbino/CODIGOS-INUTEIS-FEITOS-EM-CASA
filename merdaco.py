email = []
senha = []
merca = []
preço = []
merdadorias = []

while True:
    print("Selecione a opção:\n1-login \n2-cadastro \n3-sair ")
    sele = input("Qual opção deseja? \n")
    if sele == "1":
        login = input("Digite seu email\n")
        senha_login = input("Digite a senha\n")
        if login in email and senha_login in senha:
            while True:
                print("==============================")
                print("Digite para \n1-Ver as mercadorias \n2-Carrinho \n3-Retirar pedido do carrinho \n4-Finalizar compra \n5-sair")
                print("==============================")
                sele_menu = (input("Selecione a opção:\n"))
                if sele_menu == "1":
                    print("")
                elif sele_menu == "2":
                    print("")
                elif sele_menu == "3":
                    print("")
                elif sele_menu == "4":
                    print("")
                elif sele_menu == "5":
                    break
                else:
                    print("\nOpção invalida")
                   
        #aba de AMD
        elif login == "adm" and senha_login == "adm":
            while True:
                print("==============================")
                print("Digite para \n1-Ver mercadorias \n2-Adicionar produto \n3-Remover Produto \n4-Atualizar Produto \n5-Sair")
                print("==============================")
                sele_menu = (input("Selecione a opção:\n"))
                if sele_menu == "1":
                    print(merdadorias, end ="\n")
                elif sele_menu == "2":
                    merca_input=(input("Qual produto deseja adicionar? \n"))
                    merca.append(merca_input)
                    preço_input = (input("Qual o preço do produto? \n"))
                    preço.append(preço_input)
                    subs = merca_input , preço_input
                    merdadorias.append(subs)
                   
                    print("Produto adiconado")
                elif sele_menu == "3":
                    produ = input("Qual produto deseja deletar? \n")
                    index = merca.index(produ)
                    del merca[index]
                    del preço[index]
                    print("Produto Deletado")
                    produ1 = input("Qual vai ser o novo preço? \n")
                    preço[index] = produ1
                elif sele_menu == "4":
                    produ = input("Qual produto deseja editar? \n")
                    index = merca.index(produ)
                    produ1 = input("Qual vai ser o novo produto? \n")
                    merca[index] = produ1
                    print("Preço atual:" ,preço[index])
                    produ1 = input("Qual vai ser o novo preço? \n")
                    preço[index] = produ1

                    

                elif sele_menu == "5":
                    break
                elif sele_menu == "6":
                    print(merdadorias[index])
                else:
                    print("\nOpção invalida")

            
          


    elif sele == "2":
        email_input = input("Digite seu email:\n")
        email.append(email_input)
        senha_input = input("Digite sua senha:\n")
        senha.append(senha_input)