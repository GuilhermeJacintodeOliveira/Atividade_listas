#Questao 2 dicionario
principal = {}
backup = {}

while True:
    chave = input("Digite a chave (ou pressione Enter para finalizar): ")
    if not chave:
        break

    dado = input("Digite o dado: ")
    principal[chave] = dado
    backup[chave] = dado

    if len(principal) == 5:
        print("\nDados do dicionario principal:")
        for chave, dado in principal.items():
            print(f"{chave}: {dado}")
        principal.clear()

print("\nDicionario de backup:")
for chave, dado in backup.items():
    print(f"{chave}: {dado}")
