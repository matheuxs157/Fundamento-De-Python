import os
os.system("cls" if os.name == "nt" else "clear")

# criar um menu de opçoes 
print()
print("|**********************|")
print("|    progamas numeros  |")
print("|        python        |")             
print("|                      |")
print("|**********************|")
print()


    # escolha uma opção
    # 1) soma total
    # 2) tabuada

# desenhe o menu
print("escolha uma opção")
print("\t 1) soma total")
print("\t 2) tabuada")
opção = int(input("opção:")) #captura a opção que o usuario digitar

if opção == 1 :
    print("voce escolheu a opção 1")
    total = 0
    

    for x in range(1,3) :
        n = int(input("digite um numero: "))#7
        tptal = 0 

        total = total + n

    print(f"soma total: {total}")




else :
    print("voce escolheu a opção 2") 
    print()

    for numero in range(1,11) :
        print(f"tabuada do {numero}") 
        print()

        for i in range (1,11):
            print(f"{numero} x {i} = {numero * i}")