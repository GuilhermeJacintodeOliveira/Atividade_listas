#Questao 5 lista
import random

compradores = []
quantidade = int(input("\nQuantas pessoas compraram a rifa? "))

while quantidade <= 0:
    quantidade = int(input("Informe uma quantidade maior que zero: "))

for i in range(quantidade):
    nome = input(f"Digite o nome da pessoa {i+1}: ")
    compradores.append(nome)

ganhador = random.choice(compradores)
print("O ganhador do premio e:", ganhador)
