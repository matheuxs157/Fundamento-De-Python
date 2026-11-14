
produto =float(input("digite o preço do produto"))
percentual = float(input("digite o percentual"))
valor_de_revenda = produto * (percentual/100)  + produto
 

if percentual <= 50 :
    print(valor_de_revenda)
    print("lucro muito baixo")

else :
    print( valor_de_revenda)
    print("lucro bom")