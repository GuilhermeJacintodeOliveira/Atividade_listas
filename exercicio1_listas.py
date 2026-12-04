#Questao 1 lista
numeros = []
pares = 0
impares = 0

for i in range(5):
    numero = int(input(f"Digite o {i+1} numero inteiro: "))
    numeros.append(numero)

for numero in numeros:
    if numero % 2 == 0:
        pares += 1
    else:
        impares += 1

print("\nLista de numeros:", numeros)
print("Quantidade de numeros pares:", pares)
print("Quantidade de numeros impares:", impares)
