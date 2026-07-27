# etapa 1
beatles = []

print("Etapa 1:", beatles)


# etapa 2
beatles.append("John Lennon")
beatles.append("Paul McCartney")
beatles.append("George")
beatles.append("Harrison")

print("Etapa 2:", beatles)


# etapa 3
for nome in range(2):
    integrantes = input("\nDigite os intregrantes da banda beatles que falta\n")
    beatles.append(integrantes)

print("Etapa 3:", beatles)


# etapa 4
del beatles[4]
del beatles[4] 

print("Etapa 4:", beatles)

# passo 5
beatles.insert(0,"Ringo Starr")
print("Etapa 5:", beatles)



# testando o tamanho da lista

print ("o fabuloso", len(beatles))

