#Questao 2 lista
lista1 = []
lista2 = []

for i in range(5):
    numero = int(input(f"Digite o {i+1} numero da primeira lista: "))
    lista1.append(numero)

for i in range(5):
    numero = int(input(f"Digite o {i+1} numero da segunda lista: "))
    lista2.append(numero)

lista_junta = lista1 + lista2

print("\nPrimeira lista:", lista1)
print("Segunda lista:", lista2)
print("Lista unificada:", lista_junta)
