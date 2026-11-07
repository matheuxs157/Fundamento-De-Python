#  Receba nome, peso e altura. Calcule IMC.

# entrada
nome = (input("digite seu nome"))
altura = float(input("digite sua altura"))
peso = float(input("digite seu peso"))
# processamento
imc = peso / (altura * altura)

# saida
print(f" imc igual {imc:.2f}")