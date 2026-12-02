# Exercício 5 - Rifa da formatura

import random

participantes = []

print("=== Rifa da Formatura ===")
print("Digite o nome de quem comprou a rifa.")
print("Quando terminar, digite 'fim'.")

while True:
    nome = input("Nome: ").strip()

    if nome.lower() == "fim":
        break

    if nome == "":
        print("Você não digitou nada, tente de novo.")
        continue

    participantes.append(nome)

if len(participantes) == 0:
    print("Ninguém comprou a rifa, então não há sorteio.")
else:
    ganhador = random.choice(participantes)

    print()
    print("Total de participantes:", len(participantes))
    print("O ganhador da rifa é:", ganhador)
