cont = 0
conta=0
lista = []
while cont != 10:
    num = int(input("Digite um numero"))
    cont +=1
    lista.append(num)
print(f"Este e o maior numero da lista: {max(lista)}")
print(f"Este e o menor numero da lista: {min(lista)}")
print(f"Este e o media da lista: {sum(lista) / len(lista)}")
for i in lista:
    if i & 2 == 0:
        conta +=1
print(f"Numeros pares:{conta}")
conta = 0
for i in lista:
    if i & 2 != 0:
        conta += 1
print(f"Numeros impares {conta}")