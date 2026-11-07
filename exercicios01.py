# #1 receba a idade em anos e imprima em meses, dias,horas e minutos







# numeros, textos e booleanos
# entrada 
idade = int(input("digite a idade: "))  #pega o texto e converte para numero inteiro

# processamento
idadeEmMeses = idade * 12
idadeEmDias = idade * 365
idadeEmHoras = idade * 365 * 24
idadeEmMinutos = idade * 365* 24 * 60
print (idadeEmMeses)

# saída
print(f"sua idade em meses é: {idadeEmMeses} meses🎶")
print(f"sua idade em dias é: {idadeEmDias} dias🔥 ")
print(f"sua idade em horas é: {idadeEmHoras} horas👌 ")
print(F"sua idade em minutos é: {idadeEmMinutos} minutos")