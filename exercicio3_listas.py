# Exercício 3 - Descobrir a palavra com mais caracteres

palavras = []

print("Digite palavras. Quando quiser parar, digite 'fim'.")

while True:
    palavra = input("Palavra: ").strip()

    if palavra.lower() == "fim":
        break

    if palavra == "":
        print("Você não digitou nada, tente de novo.")
        continue

    palavras.append(palavra)

if len(palavras) == 0:
    print("Nenhuma palavra foi digitada.")
else:
    maior_palavra = palavras[0]

    # Compara o tamanho de cada palavra com a maior encontrada até agora
    for palavra in palavras:
        if len(palavra) > len(maior_palavra):
            maior_palavra = palavra

    print()
    print("Palavras digitadas:", palavras)
    print("A maior palavra é:", maior_palavra)
    print("Ela tem", len(maior_palavra), "caracteres.")
