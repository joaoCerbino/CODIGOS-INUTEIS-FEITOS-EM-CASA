print("===================BEM VINDO===================")
alunos ={}
while True:
    print("Selecione a opção\
          \n1-Cadastrar aluno" \
          "\n2-Listar Alunos" \
          "\n3-Consulta Individual" \
          "\n4-Sair")
    escolha = int(input("Escolha alguma opção\n"))
    match escolha:
        case 1:
            nome_aluno = input("Digite o nome do aluno\n").upper()
            while True:
                try:
                    nota1 = float(input("Digite a primeira Nota\n"))
                except ValueError:
                    print("Erro:Digite um numero")
                break
            while True:
                try:
                    nota2 = float(input("Digite a segunda Nota\n"))
                except ValueError:
                    print("Erro:Digite um numero")
                break
            media = (nota1+ nota2) / 2
            alunos[nome_aluno] = media
        case 2:
            print("===================Alunos Cadastrados===================")
            for c,v in alunos.items():
                print(c,"\n")
        case 3:
            consulta_aluno = input("Digite o nome do aluno").upper()
            if alunos[consulta_aluno] >= 7:
                print(f"Aluno:{consulta_aluno} Aprovado")
            elif alunos[consulta_aluno] >= 5 and alunos[consulta_aluno] <= 6.9:
                print(f"Aluno:{consulta_aluno} Recuperação")
        case 4:
            print("Saindo...")
            break