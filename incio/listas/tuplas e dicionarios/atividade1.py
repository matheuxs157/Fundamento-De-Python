# Criando uma tupla com as coordenadas de uma cidade
coordenadas = (-23.5505, -46.6333)

# Desempacotando a tupla em duas variáveis
latitude, longitude = coordenadas

# Mostrando os valores
print("Latitude:", latitude)
print("Longitude:", longitude)

# Tentando alterar um valor da tupla
coordenadas = [-23.5505, -46.6333]

coordenadas[0] = -22.9000

print(coordenadas)