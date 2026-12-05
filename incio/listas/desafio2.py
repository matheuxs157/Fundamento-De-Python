numeros = []

for i in range(4):
    numero = float(input(f"Digite o {i+1}º número: "))
    numeros.append(numero)

soma = sum(numeros)

print("Os números digitados foram:", numeros)
print("A soma dos números é:", soma)