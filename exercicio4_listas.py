# Exercício 4 - Média geométrica entre o menor e o maior elemento da lista L
# Você pode trocar os valores da lista L abaixo para testar com outros números.

L = [4, 9, 16, 25, 36, 2]

if len(L) == 0:
    print("A lista L está vazia, preencha com alguns números.")
    raise SystemExit

menor = min(L)
maior = max(L)

# Média geométrica de dois números: raiz quadrada do produto entre eles
produto = menor * maior

if produto < 0:
    print("Não é possível calcular a média geométrica: o produto é negativo.")
else:
    media_geometrica = produto ** 0.5

    print("Lista L:", L)
    print("Menor elemento:", menor)
    print("Maior elemento:", maior)
    print("Média geométrica entre o menor e o maior:", round(media_geometrica, 2))
