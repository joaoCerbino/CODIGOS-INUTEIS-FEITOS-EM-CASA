# Solicita que o usuário insira uma palavra
word_without_vowels = []
us = input("Digite algo: ")
# e atribua-a à variável user_word.
user_word = us.upper()
rof = len(user_word)

for letter in range(rof):
    # Preenchao corpo do loop for.
    if rof in letter:
        continue  
    word_without_vowels.append(letter)
  

print(word_without_vowels)

