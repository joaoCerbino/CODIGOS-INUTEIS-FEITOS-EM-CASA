import os
nome_pasta = input("Digite o nome da pasta")

nome_arquivo = input("Digite o nome do arquivo")

nome_arquivo += ".txt"

os.mkdir(nome_pasta)

os.chdir(nome_pasta)

with open (nome_arquivo,"w") as f:
    f.write("TUDO CERTO NADA RESOLVIDO")