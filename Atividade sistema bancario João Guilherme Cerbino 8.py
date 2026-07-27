
nome = []
senha = []
telefone = []
endereco = []
cpf=[]
agencia = []
saldo = []
email =[]
data = []
tipo_conta =[]
limite_credito =[]
conta =[]



print("\n-================== Sistema Bancario -==================")
while True:
    print("\n-================== Escolha a opção -==================")
    print("\n1- Para Login","2- Para Cadastro","3 -Sair", sep="\n")
    menu = (input("\nSelecione uma opção: "))
    if menu == "1":

        login = input("\nDigite seu nome: ")
        senha_login = input("\n Digite sua senha: ")

        if login in nome and senha_login in senha or login == "adm" and senha_login == "adm":
            while True:


                print("\n-================== Escolha a opção -==================")
                print("1.Consulta de cadastro", "2.Exclusão de cadastro" ,"3.Ver saldo","4.Depósito","5.Saque","6.Editar Dados","7.Sair" , sep="\n")
                menu_sistema = (input("Selecione sua opção\n"))

                if menu_sistema == "1":
                    try:
                        consulta = input("\nDigite o cpf:")
                        if consulta in cpf:
                            print(cpf.index(consulta))
                        
                            consulta = int(input("\nDigite o index do clinte: "))
                            print(nome[consulta]) 
                            print(senha[consulta]) 
                            print(telefone[consulta])
                            print(endereco[consulta])
                            print(cpf[consulta])
                            print(agencia[consulta])
                            print(saldo[consulta]) 
                            print(email[consulta])
                            print(data[consulta]) 
                            print(tipo_conta[consulta])
                            print(limite_credito[consulta])
                            print(conta[consulta])
                        else:
                            print("Cpf invalida")
                    except TypeError:
                        continue
                    except ValueError:
                        continue
                    except IndexError:
                        continue

                elif menu_sistema == "2":
                    try:
                        consulta = int(input("\nDigite o numero do index: "))
    
                        del conta[consulta]
                        del cpf[consulta]
                        del nome[consulta] 
                        del senha[consulta] 
                        del telefone[consulta]
                        del endereco[consulta]
                        del saldo[consulta]
                        del agencia[consulta]
                        del email[consulta]
                        del data[consulta] 
                        del tipo_conta[consulta]
                        del limite_credito[consulta]
                    except ValueError:
                        print("Erro")
                        continue
                    except IndexError:
                        print("Erro")
                        continue
                    except TypeError:
                        continue
                    


                elif menu_sistema == "3":
                    try:
                        veri =  input("Verificação de usuario digite sua senha: ")
                        if veri in senha:
                            consulta = int(input("\nDigite seu index: "))
                            print(saldo[consulta])
                    except ValueError:
                        continue
                    except IndexError:
                        continue
                    except TypeError:
                        continue


                    else:
                        print("senha invalida")


                elif menu_sistema == "4":
                    try:
                        veri =  (input("Verificação de usuario digite sua senha: "))
                        if veri in senha:
                            veri =  (input("\nDigite o numero da conta : "))
                            if veri in conta:
                                consulta = int(input("\nDigite seu index: "))
                                saldo_input = float(input("\n Quantos reais vc deseja depositar: "))
                                saldo[consulta] += saldo_input
                                print("\nSeu saldo atual e de: ",saldo)
                    except ValueError:
                        continue
                    except IndexError:
                        continue
                    except TypeError:
                        continue
                    else:
                        print("\nSenha Invalida")



                elif menu_sistema == "5":
                    try:
                        veri =  (input("Verificação de usuario digite sua senha: "))
                        if veri in senha:
                            saldo_input=float(input("\nQuantos reais vc deseja sacar: "))
                            consulta = int(input("\nDigite seu index: "))
                            if saldo_input > saldo[consulta]:
                                print("Saldo insuficiente")
                    except ValueError:
                        continue
                    except IndexError:
                        continue
                    except TypeError:
                        continue



                    else:
                        saldo[consulta] -= saldo_input
                        print("\nSeu saldo atual e de : ",saldo[consulta])
                elif menu_sistema == "6":
                    while True:
                        try:

                            print("Selecione o Dado a ser alterado:","1 – Nome","2 – Endereço","3 – Telefone","4 – CPF","5 – Agência","6 - Número da conta","7 - E-mail","8 - Data de Nascimento","9 - Tipo de conta","10 - Senha","11 - Limite de crédito","12 - sair", sep="\n")
                            menu_edit_dados = input("\nSelecione a opção desejada ou 12 para voltar: ")
                            if menu_edit_dados == "1":
                                consulta = int(input("\nDigite seu index: "))
                                new_name = input("\nDigite o novo nome ")
                                nome[consulta] = new_name
                            elif menu_edit_dados == "2":
                                consulta = int(input("\nDigite seu index: "))
                                novo_endere = input("\nDigite o novo endereço ")
                                endereco[consulta] = novo_endere
                            elif menu_edit_dados == "3":
                                consulta = int(input("\nDigite seu index: "))
                                novo_tele = input("\nDigite o novo Telefone ")
                                telefone[consulta] = novo_tele
                            elif menu_edit_dados == "4":
                                consulta = int(input("\nDigite seu index: "))
                                novo_cpf = input("\nDigite o novo cpf ")
                                cpf[consulta] = novo_cpf
                            elif menu_edit_dados == "5":
                                consulta = int(input("\nDigite seu index: "))
                                novo_agencia = input("\nDigite o nova Agencia ")
                                agencia[consulta] = novo_agencia
                            elif menu_edit_dados == "6":
                                consulta = int(input("\nDigite seu index: "))
                                nova_conta = input("\nDigite o novo numero da conta ")
                                conta[consulta] = nova_conta
                            elif menu_edit_dados == "7":
                                consulta = int(input("\nDigite seu index: "))
                                novo_email = input("\nDigite o novo email ")
                                email[consulta] = novo_email
                            elif menu_edit_dados == "8":
                                consulta = int(input("\nDigite seu index: "))
                                nova_data = input("\nDigite o nova data  ")
                                data[consulta] = nova_data
                            elif menu_edit_dados =="9":
                                consulta = int(input("\nDigite seu index: "))
                                novo_tipo_conta = input("\nDigite o novo tipo de conta")
                                tipo_conta[consulta] = novo_tipo_conta
                            elif menu_edit_dados =="10":
                                consulta = int(input("\nDigite seu index: "))
                                nova_senha = input("\nDigite o nova senha  ")
                                senha[consulta] = nova_senha
                            elif menu_edit_dados =="11":
                                consulta = int(input("\nDigite seu index: "))
                                novo_limite = input("\nDigite o novo limite ")
                                limite_credito[consulta] = novo_limite
                            elif menu_edit_dados == "12":
                                print("\nVoltando...")
                                break
                            else:
                                print("Opção invalida")
                        except ValueError:
                            continue
                        except IndexError:
                            continue
                        except TypeError:
                            continue

                    
                



                elif menu_sistema == 7:
                    break 



    elif menu == "2":
        try:
            nome_input = input("\nDigite seu nome completo: ")
            nome.append(nome_input)
            endereco_input = input("\nDigite seu endereço: ")
            endereco.append(endereco_input)
            telefone_input = (input("\nDigite seu numero de telefone: "))
            telefone.append(telefone_input)
            cpf_input = input("\nDigite seu CPF: ")
            cpf.append(cpf_input)
            conta_input = (input("\nDigite o numero da conta"))
            conta.append(conta_input)
            agencia_input =  (input("\nDigite qual a sua agencia: "))
            agencia.append(agencia_input)
            saldo_input = float(input("\nDigite seu saldo: "))
            saldo.append(saldo_input)
            email_input = input("\nDigite seu email: ")
            email.append(email_input)
            data_input = input("\nDigite sua data de nascimento: ")
            data.append(data_input)
            tipo_conta_input = input("\nQual o tipo da sua conta corrente ou poupança: ")
            tipo_conta.append(tipo_conta_input)
            senha_input = input("\nDigite sua senha: ")
            senha.append(senha_input)
            limite_credito_input = (input("Digite o limite do seu cartão de credito: "))
            limite_credito.append(limite_credito_input)
            
            clientes = telefone,endereco,nome,cpf,agencia,saldo,email,data,tipo_conta,senha,limite_credito
        except ValueError:
            continue
        except IndexError:
            continue
        except TypeError:
             continue
        
        
    elif menu == "3":
        break
    else:
        print("Opção invalida")
print("Saindo....")
print("Voce fechou o banco")
