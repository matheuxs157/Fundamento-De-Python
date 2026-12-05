# Criando um dicionário de um produto
produto = {
    "nome": "Notebook",
    "preço": 2500.00,
    "estoque": 10
}

# Aumentando o preço em 10%
produto["preço"] = produto["preço"] * 1.10

# Adicionando a chave categoria
produto["categoria"] = "Eletrônicos"

# Exibindo o dicionário atualizado
print(produto)