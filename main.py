entrada = []
saida = []

def mostrar_menu():
    return int(input("Selecione uma opção:\n\n" \
    "1 - Adicionar entrada\n" \
    "2 - Adicionar saída\n" \
    "3 - Mostrar relatório\n"
    "0 - sair\n\n"))

def adicionar_entrada():
    valor = float(input("Digite um valor: "))
    tipo = input("Qual o tipo dessa entrada (salário, extra, etc...):")
    print("\n")
    entrada.append((valor, tipo))
    print("Entrada adicionada")

def adicionar_saida():
    valor = float(input("Digite um valor: "))
    tipo = input("Qual o tipo dessa entrada (alimentação, academia, etc...):")
    print("\n")
    saida.append((valor, tipo))
    print("Saída adicionada")

def mostrar_relatorio():
    soma_entrada = 0
    soma_saida = 0

    print("====== RELATÓRIO FINANCEIRO ======")     

    print("Entradas:")
    for valor, tipo in entrada:           
           print (f"{tipo}: R$ {valor}")
           soma_entrada += valor

    print(f"\nTotal de entradas: R$ {soma_entrada}\n")

    print("Saídas:")
    for valor, tipo in saida:
       print(f"{tipo}: R$ {valor}")
       soma_saida += valor
    
    print(f"\nTotal de saidas: R$ {soma_saida}\n")

    saldo = soma_entrada - soma_saida

    print(f"Seu saldo final é de: {saldo}")

menu = mostrar_menu()

while menu != 0:   

    if menu == 1:
     adicionar_entrada()

    elif menu == 2:
     adicionar_saida()  

    elif menu == 3:
     mostrar_relatorio()
    
    else:
       print("Opção inválida")       
    menu = mostrar_menu()
        
        
    