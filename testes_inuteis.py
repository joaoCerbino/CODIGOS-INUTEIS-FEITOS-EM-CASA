class Vendedor:
    def __init__(self,nome):
        self.nome = nome
        self.vendas = 0
    def vendeu(self,vendas):
        self.vendas = vendas

    def bateu(self,meta):
        if meta > self.vendas:
            print(f"{self.nome} Não Bateu a meta")
        
        else:
            print(f"{self.nome}Não Bateu a meta")

a = input("Digite o nome do Vendendo")
lan = int(input("Digite qual a meta do vendedor"))
quanto= int(input(f"Digite quantos itens {a} ja vendeu"))

vendis = Vendedor(a)
vendis.vendeu(quanto)
vendis.bateu(lan)

vendis.bateu

        