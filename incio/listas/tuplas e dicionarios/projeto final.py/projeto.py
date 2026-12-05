# "import" é como pegar uma ferramenta emprestada de uma caixa de ferramentas.
# Aqui pegamos o "random", que sabe sortear coisas.
import random

# Nosso "livro de receitas": um DICIONÁRIO.
# Chave (nome do prato) -> Valor (lista de ingredientes).
RECEITAS = {
    "Macarronada": ["macarrão", "molho de tomate", "queijo"],
    "Arroz com feijão e ovo": ["arroz", "feijão", "ovo"],
    "Omelete": ["ovo", "queijo", "tomate"],
    "Sopa de legumes": ["cenoura", "batata", "cebola"],
    "Panqueca": ["farinha", "ovo", "leite"],
    "Salada com frango": ["alface", "tomate", "frango"],
    "Tapioca": ["tapioca", "queijo", "ovo"],
}
# O nome está em MAIÚSCULAS porque é uma CONSTANTE:
# um aviso de "esse valor não deve mudar durante o programa".


# FUNÇÃO 1: sorteia os pratos da semana.
# Recebe quantos dias a pessoa quer planejar e devolve uma lista de pratos.
def sortear_cardapio(dias):
    # list(RECEITAS) pega só os NOMES dos pratos (as chaves do dicionário).
    # random.sample sorteia sem repetir, como tirar papeizinhos de um chapéu
    # e não devolver nenhum: o mesmo prato não cai duas vezes.
    return random.sample(list(RECEITAS), dias)
    
    #random.sample(sequence, k)
    # Sequência: de onde sortear (o chapéu com os papeizinhos).
    # k: quantas infos sortear (quantos papeizinhos tirar).


# FUNÇÃO 2: soma todos os ingredientes do cardápio.
# Recebe a lista de pratos e devolve um dicionário: ingrediente -> quantidade.
def montar_lista_de_compras(cardapio):
    compras = {}  # começa com uma "dicionario de compras" vazia

    # Para cada prato sorteado...
    for prato in cardapio:
        # ...olhamos cada ingrediente daquele prato
        # (RECEITAS[prato] é a lista de ingredientes dele).
        for ingrediente in RECEITAS[prato]:
            # .get(ingrediente, 0) pergunta: "quantos desse eu já anotei?"
            # Se ainda não anotou nenhum, assume 0. Depois soma +1.
            # É como riscar um traço no caderno cada vez que o ingrediente aparece.
            compras[ingrediente] = compras.get(ingrediente, 0) + 1

    return compras  # devolve a lista de compras pronta


# FUNÇÃO 3: grava o cardápio e as compras em um arquivo de texto.
def salvar(cardapio, compras):
    # open(..., "w") abre o arquivo para ESCREVER (se não existir, ele cria).
    # "with" garante que o arquivo será fechado sozinho no final,
    # como uma porta de mola que fecha atrás de você.
    # encoding="utf-8" faz os acentos (ç, ã, é) saírem certinhos.
    with open("semana.txt", "w", encoding="utf-8") as arquivo:
        arquivo.write("CARDÁPIO DA SEMANA\n")  # "\n" significa "pular linha"

        # enumerate numera os itens da lista para nós.
        # start=1 faz a contagem começar do 1 (e não do 0): Dia 1, Dia 2...
        for i, prato in enumerate(cardapio, start=1):
            arquivo.write(f"Dia {i}: {prato}\n")  # o "f" deixa colocar variáveis no texto

        arquivo.write("\nLISTA DE COMPRAS\n")

        # .items() entrega o par (ingrediente, quantidade) de cada vez.
        for ingrediente, qtd in compras.items():
            arquivo.write(f"- {ingrediente} (usado em {qtd} receita(s))\n")


# ------------------- PROGRAMA PRINCIPAL -------------------
# "try" = "vou tentar fazer isso". Se algo der errado, cai no "except"
# em vez de o programa quebrar com uma mensagem feia.
try:
    # input() sempre devolve TEXTO, então int() converte para número.
    # Se a pessoa digitar "abc", o int() reclama com um ValueError.
    dias = int(input("Quantos dias quer planejar? "))

    cardapio = sortear_cardapio(dias)              # 1) sorteia os pratos
    compras = montar_lista_de_compras(cardapio)    # 2) soma os ingredientes
    salvar(cardapio, compras)                      # 3) grava tudo no arquivo
    print("Pronto! Veja o arquivo semana.txt")

# Plano B: se a pessoa digitar letras OU pedir mais dias do que
# receitas existem (o random.sample também reclama com ValueError).
except ValueError:3

print("Digite um número de dias menor ou igual a", len(RECEITAS)) 