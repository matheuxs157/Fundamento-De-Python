# Receba ano de nascimento e ano atual. Calcule idade e semanas.

# entrada
anoNascimento =int(input("digite o ano que voce nasceu: "))
anoAtual = int(input("digite o ano atual: "))
               
# processamento
idade = anoAtual - anoNascimento
idadeSemana = 4 * 12 * idade

# saida
print(f"sua idade é: {idade} ano(s)")
print(f"sua idade em semanas: {idadeSemana} semana(s)")