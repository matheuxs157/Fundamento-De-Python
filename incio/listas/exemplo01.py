nome = "matheus"
nome = "gpc"

nomes = ["matheus", "thiago", "pepe"]
# matheus = 0
# thiago = 1
# pepe = 2

aleatorio = [1.43, 34, "teste"]

# ----------manipulção de lista----------

fruta = ["maça", "banana", "abobora", "tomate", "morango"]
print(*fruta, sep = ", ")
print(f"A fruta do indice 2 é: {fruta[2]}")

fruta.append("pere")

print(fruta)

fruta.insert(3, "carambola")
print(fruta)

fruta.remove("banana")
fruta.pop(0)

fruta.sort(key=str.lower)



print(len(fruta))




# trabalhando com lista e laços

itens_compra = ["arvore de natal", 
                "bolinha de natal",
                "pisca pisca"]


print(itens_compra)

for item in itens_compra :
    print("rodou")