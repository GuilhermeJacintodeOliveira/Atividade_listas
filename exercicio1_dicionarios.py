#Questao 1 dicionario
agenda = {}

while True:
    cpf = input("Digite o CPF (ou pressione Enter para finalizar): ")
    if not cpf:
        break

    nome = input("Digite o nome: ")
    idade = input("Digite a idade: ")
    telefone = input("Digite o telefone: ")

    agenda[cpf] = {
        "nome": nome,
        "idade": idade,
        "telefone": telefone,
    }

for cpf, dados in agenda.items():
    print(f"{cpf}: {dados['nome']}-{dados['idade']}-{dados['telefone']}")
