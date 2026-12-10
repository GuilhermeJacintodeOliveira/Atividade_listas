#Questao 3 dicionario
pessoas = {}

while True:
    nome = input("Digite o nome (ou pressione Enter para finalizar): ")
    if not nome:
        break

    idade = int(input("Digite a idade: "))
    cpf = input("Digite o CPF: ")

    pessoas[cpf] = {
        "nome": nome,
        "idade": idade,
    }

menores = {}

for cpf, dados in list(pessoas.items()):
    if dados["idade"] < 18:
        menores[cpf] = pessoas.pop(cpf)

print("\nPessoas com 18 anos ou mais:")
for cpf, dados in pessoas.items():
    print(f"{cpf}: {dados['nome']}-{dados['idade']}")

print("\nPessoas menores de 18 anos:")
for cpf, dados in menores.items():
    print(f"{cpf}: {dados['nome']}-{dados['idade']}")
