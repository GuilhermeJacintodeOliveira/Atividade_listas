# Exercício 1 - Contar números pares e ímpares

numeros = []

print("Digite números inteiros. Quando quiser parar, digite 'fim'.")

while True:
    entrada = input("Número: ").strip()

    if entrada.lower() == "fim":
        break

    try:
        numero = int(entrada)
        numeros.append(numero)
    except ValueError:
        print("Valor inválido! Digite apenas números inteiros.")

pares = 0
impares = 0

# Percorre a lista e conta cada tipo de número
for numero in numeros:
    if numero % 2 == 0:
        pares += 1
    else:
        impares += 1

print()
print("Lista digitada:", numeros)
print("Quantidade de números pares:", pares)
print("Quantidade de números ímpares:", impares)
