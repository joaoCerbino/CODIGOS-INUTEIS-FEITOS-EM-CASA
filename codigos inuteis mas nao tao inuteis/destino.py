sele_destino = "a"
dicio = {
   "Cidade" : [],
   "Valor" : [],
   "Vagas" : []

}


def destiny():
   while True:
      try:
         nome_destino = (input("Digite o nome do destino: ")).upper().capitalize()
      except ValueError:
         continue
      except IndexError:
         continue
      except TypeError:
         continue
      else:
         break
   while True:
      try:
         valor = float(input("Digite o valor da passagem: "))
      except ValueError:
         continue
      except IndexError:
         continue
      except TypeError:
         continue
      else:break
   while True:
      try:
         quantidades_vagas = int(input("Digite a quantidade de vagas: "))
      except ValueError:
         continue
      except IndexError:
         continue
      except TypeError:
         continue
      else:
         break
   dicio["Cidade"].append(nome_destino)
   dicio["Valor"].append(valor)
   dicio["Vagas"].append(quantidades_vagas)

while True:
   print("Selecione a opção\n1-Cadastrar Destino\n2-Comprar viagem\n3-Consultar vagas restantes\n4-Encerrar Sistema")
   menu_sele = input("Escolha sua opção: ") 
   match menu_sele:
      case "1":
         destiny()

      case "2":
         for chave,valor in dicio.items():
            print(chave,valor)
         while True:
            try:
               sele_destino = input("Para onde você deseja ir:\n").upper()
            except ValueError:
                continue
            except IndexError:
                  continue
            except TypeError:
                continue
            else:
             break

         while True:
            try:
               quanti_vagas = int(input("Digite a quantidade de vagas desejadas\n"))
            except ValueError:
                continue
            except IndexError:
               continue
            except TypeError:
             continue
            else:
                break   

         try:
            for key in dicio["Cidade"]:
               dex = dicio["Cidade"].index(sele_destino)
            dicio["Vagas"][dex] = dicio["Vagas"][dex] - quanti_vagas
         except ValueError:
          continue
         except IndexError:
          continue
         except TypeError:
          continue
         except NameError:
            continue
         else:
          break
         
      case "3":
         try:
            for i in dicio["Cidade"]:
               print(f"Viagens disponiveis {i}")
            veri_vagas = input("Digite qual destino você quer ver a vagas disponiveis:\n").upper()
            dex = dicio["Cidade"].index(veri_vagas)
            print(f"Para seu destino tem {dicio["Vagas"][dex]} vagas disponivel")
         except ValueError:
          continue
         except IndexError:
          continue
         except TypeError:
          continue
         except NameError:
            continue
            


      

      case "4":
         break
      
print("Saindo...")
   
