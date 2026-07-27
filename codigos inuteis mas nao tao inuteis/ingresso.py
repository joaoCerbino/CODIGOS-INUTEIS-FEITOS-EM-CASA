carrinho = {"Pista":0,"Vip":0,"Camarote":0}
print("========================Bem vindo a compra de ingresso========================")

cliente = input("\nDigite seu nome:\n")
while True:
    print("Selecione uma opção\
          \n1-Finalizar Compra " \
          "\n2-Exibir Resumo da compra" \
          "\n3-Mostrar Valor total" \
          "\n4-Adicionar ingresso no carrinho" \
          "\n5-Retirar ingresso"
          "\n6-Sair")
    try:
        menu = int(input("Selecione uma opção:\n"))
        match menu:
            case 1:
                if carrinho["Camarote"] == 0 and carrinho["Pista"] == 0 and carrinho["Vip"] == 0:
                    print("Você não tem nenhum item no carrinho de comprar")
                else:
                    print("Compra finalizada")
                    break
            case 2:
                for chave,valor in carrinho.items():
                    print(chave,valor,"\n")
            case 3:
                total_pista = carrinho["Pista"] * 50
                total_vip = carrinho["Vip"] * 120
                total_camarote = carrinho["Camarote"] * 250
                total = total_camarote + total_vip + total_pista
                print(f"O total da compra esta em R${total}")
                
            case 4:
                while True:
                    try:
                        print("Qual ingresso deseja comprar\
                            \n1-Pista:R$50\
                            \n2-Vip:R$120\
                            \n3-Camarote:R$250" \
                            "\n4-Sair")
                        escolha = int(input("Selecione o tipo de ingresso:\n"))
                        match escolha:
                            case 1:
                                carrinho["Pista"] += 1
                                print("Pista adicionado ao carrinho")
                            case 2:
                                carrinho["Vip"] += 1
                                print("Vip adicionado ao carrinho")
                            case 3:
                                carrinho["Camarote"] += 1
                                print("Camarote adicionado ao carrinho")
                            case 4:
                                break
                    except ValueError:
                        print("Digite apenas numeros")
                        continue
            case 5:
                if carrinho["Camarote"] == 0 and carrinho["Pista"] == 0 and carrinho["Vip"] == 0:
                    print("\nVocê não tem nenhum item no carrinho")
                    continue
                while True:
                    try:
                        print("Qual ingresso você deseja de remover do carrinho\
                            \n1-Pista\
                            \n2-Vip\
                            \n3-Camarote"\
                            "\n4-Sair")
                        escolha = int(input("Selecione o tipo de ingresso:\n"))
                        match escolha:
                            case 1:
                                carrinho["Pista"] -= 1
                                print("Pista removido do carrinho")
                            case 2:
                                carrinho["Vip"] -= 1
                                print("Vip removido do carrinho")
                            case 3:
                                carrinho["Camarote"] -= 1
                                print("Camarote removido do carrinho")
                            case 4:
                                break
                    except ValueError:
                        print("Digite apenas numeros")
                        continue
            case _:
                print("Opção invalida")
    except ValueError:
        print("Opção invalida")
        continue
                    
