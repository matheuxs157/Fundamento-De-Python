nome = input("seu nome")
cargo = input("seu cargo")
salario = float(input("seu salario"))
salario_ac = salario * 1.30

if salario <=500 :
    salario * 1.1
    print(f"{nome}, com {cargo} voce recebe um salario de {salario} voce recebe ajustado {salario_ac}")

else  :
    print(f"ola{nome} ganhando {salario} voce nao recebera reajuste")