#Questao 3 lista
palavras = []

for i in range(5):
    palavra = input(f"Digite a {i+1} palavra: ")
    palavras.append(palavra)

maior_palavra = max(palavras, key=len)

print("\nLista de palavras:", palavras)
print("Palavra com mais caracteres:", maior_palavra)
print("Quantidade de caracteres:", len(maior_palavra))
