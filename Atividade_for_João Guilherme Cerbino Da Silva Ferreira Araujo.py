print("======================================== BEM VINDO ========================================")
nome_res = []
cidades = []
estados = []
quantidade_fun = []
clien = []
fatu = []
quantidade_pEN = []
quantidade_pCAN = []
nota = []
quantidade_pra = []
cont =0
som = 0
while True:
    try:
        sele = input("Selecione a opão\n1-cadastrar restaurante\n2-Calculos e analises\n3-Relatorios\n4-Estatisticas adionais\n5-Sair\n")
        if sele == "1":
            Nome_do_restaurante = input("Digite o nome do restaurante: ") 
            Cidade = input("Digite a cidade: ")
            Estado  = input ("Digite o estado: ")
            Quantidade_de_funcionários = int (input("Digite a quantidade de funcionarios: ")) 
            Quantidade_de_clientes_atendidos_no_mês = int(input("Digite a quantidade de clientes por mes: ")) 
            Faturamento_mensal = float(input("Digite o faturamento do restaruante: ")) 
            Quantidade_de_pedidos_entregues = int(input("Digite a quantidades de pedidos entregue: ")) 
            Quantidade_de_pedidos_cancelados = int(input("Digite o numeros de pedidos cancelados: ")) 
            Nota_média = int(input ("Digite a nota media dos clientes de (0 a 10): ")) 
            Quantidade_de_pratos = int(input("Digite a quantidade de pratos do restaurante: "))
            nome_res.append(Nome_do_restaurante)
            cidades.append(Cidade)
            estados.append(Estado)
            quantidade_fun.append(Quantidade_de_funcionários)
            clien.append(Quantidade_de_clientes_atendidos_no_mês)
            fatu.append(Faturamento_mensal)
            quantidade_pEN.append(Quantidade_de_pedidos_entregues)
            quantidade_pCAN.append(Quantidade_de_pedidos_cancelados)
            nota.append(Nota_média)
            quantidade_pra.append(Quantidade_de_pratos)
        elif sele == "2":
            for i in range(len(nome_res)):
                acha_mai = max(fatu)
                dex = fatu.index(acha_mai)
            print(f"Restaurante com o maior faturamento: {nome_res[dex]}")
            for i in range(len(nome_res)):
                acha_mai = min(quantidade_pCAN)
                dex = quantidade_pCAN.index(acha_mai)
            print(f"Restaurante com menos pedidos cancelados:  {nome_res[dex]}")
            
            for i in quantidade_fun:
                cont =0
                som = 0
                if i >= 20:
                    acha_dex = quantidade_fun.index(i)
                    cont_c= clien[acha_dex]
                    som = som + int(cont_c)
                    cont += 1
        
            print(f"A média de clientes atendidos dos restaurantes com mais de 20 funcionários e de: {som / cont}")
            for i in range(len(quantidade_pEN)):
                total = sum(quantidade_pEN)
                total_cance = sum(quantidade_pCAN)
                porc = total_cance / 100
                media_cancelento =total * porc 
            print(f"A margem de cancelamento e de: {media_cancelento}%")
            for i in range(len(nota)):
                total = len(nota)
                soma = sum(nota)
            print(f"A media das avalições e de {soma / total}")
            for i in range(len(fatu)):
                total = len(fatu)
                soma = sum(fatu)
                tudo_fat = soma / total
            print(f"A media de faturamente e de:{tudo_fat:.2f}")
        elif sele == "3":
            for i in quantidade_pra:
                if i >= 100:
                    dex = quantidade_pra.index(i)
                    print("Esses são os restaurant com mais de 100 pratos diferente: ",nome_res[dex])
            for i in nome_res:
                dex = nome_res.index(i)
                noto = nota[dex]
                if noto == 10:
                    print(f"restaurante nota 10:{i}")
            for i in range(len(quantidade_pEN)):
                suma = max(quantidade_pEN)
                dex = quantidade_pEN.index(suma)
            print(f"O restaurante com mais pedidos atendidos e o:{nome_res[dex]}")
            for i in nome_res:
                dex = nome_res.index(i)
                noto = fatu[dex]
                if noto > 100000:
                    print(f"Restaurantes com mais de R$100.000,00 de faturamento:{i}")
        elif sele == "4":
            for i in nome_res:
                tudoa = sum(fatu)
                media = tudoa / len(fatu)
                dex = nome_res.index(i)
                noto = fatu[dex]
                if noto > media:
                    print(f"Restaurante com o faturamento maior que a media:{i}")
            for i in clien:
                maior= max(clien)
                if i == maior:
                    dex = clien.index(i)
                    print(f"A cidade com o maior faturamento:{cidades[dex]}")
            for i in nome_res:
                dex = nome_res.index(i)
                tomo = nota[dex]
                cont = 0
                if tomo > 8:
                    cont += 1
                    total = len(nome_res)
                    porc = (cont / total) * 100
            print(f"A porcetagem de restaurante com nota maior que 8: {porc:.2f} % ")
            print(f"A soma de todos os pedido cancelados e de {sum(quantidade_pCAN)}")
        elif sele == "5":
            break
            
    except TypeError:
        print("Erro")
    except ValueError:
        print("Erro")
    except NameError:
        print("Erro")
    except ZeroDivisionError:
        print("Erro")
print("Saindo...")
print("Programa finalizado")

