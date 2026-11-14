# faça um programa que recebe nome, cargo e salario de um funcionario
# se o funcionario ganhar abaixo de 1000 reais, calcule o acrescido de 10% ao final=
# exiba o nome, cargo e o salario desse funcionario

nome = input("seu nome")
cargo = input("seu cargo")
salario = float(input("seu salario"))
salario_ac = salario * 1.10

if salario <=1000 :
    salario * 1.1
    print(f"{nome}, com {cargo} voce recebe um salario de {salario} voce ira receber um reajuste de {salario_ac}")