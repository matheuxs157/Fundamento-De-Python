lista =[643, 84.0, "shfshd"]

tuplas = ()
data_nascimento = (5, 5, 2010)
print(data_nascimento[2])

# desempacotar a tupla
dia, mes, ano = data_nascimento

print(f"o pietro nasceu em:{dia}/{mes}/{ano}*")



alunos = ["brenda", "thiago", "kelvyn"]

aluna = {"nome": "brenda", "idade": "25", "nota":10}
aluno = {"nome": "thiago", "idade": "16", "nota":9.9}
aluno = {"nome": "kelvyn", "idade": "18", "nota":8}

print(aluno.get("idade"))
print(aluno.items())

for chave, valor in aluno.items():
    print(chave, "->", valor)
    {"nome": "brenda", "idade": "25", "nota":10}
    {"nome": "thiago", "idade": "16", "nota":9.9}
    {"nome": "kelvyn", "idade": "18", "nota":8}

for i in alunos:
    print(i["nome"], "tirou a nota: ", i["nota"])