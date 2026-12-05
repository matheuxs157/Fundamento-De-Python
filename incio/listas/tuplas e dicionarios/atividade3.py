# Criando uma agenda com 3 contatos
agenda = {
    "João": "11987654321",
    "Maria": "11912345678",
    "Pedro": "11955556666"
}

# Pedindo o nome ao usuário
nome = input("Digite o nome do contato: ")

# Buscando o telefone usando .get()
telefone = agenda.get(nome)

# Verificando se o contato existe
if telefone:
    print("Telefone:", telefone)
else:
    print("Contato não encontrado")