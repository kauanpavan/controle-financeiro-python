menu = 1
entrada = []
saida = []


while menu != 0:
    menu = int(input("Selecione uma opção:\n\n" \
    "1 - Adicionar entrada\n" \
    "2 - Adicionar saída\n" \
    "3 - Mostrar relatório\n"
    "0 - sair\n\n"))

    print("\n")

    if menu == 1:
     valor_1 = float(input("Digite um valor: "))
     tipo_1 = input("Qual o tipo dessa entrada (salário, extra, etc...):")
     print("\n")
     entrada.append((valor_1,tipo_1))     

    elif menu == 2:
     valor_2 = float(input("Digite um valor: "))
     tipo_2 = input("Qual o tipo dessa entrada (alimentação, academia, etc...):")
     print("\n")
     saida.append((valor_2, tipo_2))

    elif menu == 3:
        soma_entrada = 0
        soma_saida = 0
        print("====== RELATÓRIO FINANCEIRO ======")     
        print("\n")
        print("Entradas:\n")
        for i in entrada:           
           print (f"{i[1]}: {i[0]}")
           soma_entrada += i[0]
        print(f"Seus ganhos foram de: {soma_entrada}")
        print("\n") 

        print("Saídas:\n")
        for i in saida:
           print(f"{i[1]}: {i[0]}")
           soma_saida += i[0]
        print(f"Seus gastos foram de: {soma_saida}")
        print("\n")

        saldo = soma_entrada - soma_saida
        print(f"Seu saldo final é: {saldo}")
if menu == 0:
   print("Programa finalizado.")