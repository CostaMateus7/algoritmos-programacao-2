fila = []

def enfileirar(item):
    fila.append(item)
    print(f"Item '{item}' inserido na fila. \n")

def desenfileirar():
    if len(fila) > 0:
        item = fila.pop(0)
        print(f"Item '{item}' retirado da fila.\n")
    else:
        print("A fila está vazia. Não há itens para retirar. \n")

def consultar():
    if len(fila) > 0:
        print(f"O item do início da fila é: '{fila[0]}' \n")
    else:
        print("A fila está vazia. Não há itens para consultar. \n")

def contar():
    print(f"O número de itens na fila é: {len(fila)}\n")

def menu():
    while True:
        print("\n Escolha uma das opções abaixo: ")
        print("1. inserir um novo item (enfileirar)")
        print("2. retirar um item (desenfileirar)")
        print("3. Consultar o item do início da fila")
        print("4. Contar o número de itens na fila")
        print("5. Sair do programa")
        switch = int(input("Digite a opção desejada: "))

        if switch == 1:
            item = input("Digite o item a ser inserido: ")
            enfileirar(item)
        elif switch == 2:
            desenfileirar()
        elif switch == 3:
            consultar()
        elif switch == 4:
            contar()  
        elif switch == 5:       
            print("Saindo do programa.")
            break
        else:
            print("Opção inválida. Por favor, escolha uma opção válida.\n")  

menu() 