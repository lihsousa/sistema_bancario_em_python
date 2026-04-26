# As """ """ permitem criar strings multilinha
# Isso é usado para mostrar um menu formatado no terminal

menu = """

[1] Depositar
[2] Sacar
[3] Extrato
[4] Sair

=> """
# --------------------------------------------
# Variáveis
#---------------------------------------------

saldo = 500
limite = 500
extrato = ""
numero_saques = 0
LIMITE_SAQUES = 3


# --------------------------------------------

while True: # loop infinito
    try:
        opcao = int(input(menu))
    except ValueError:
        print("Digite apenas números válidos.")
        continue

    if opcao == 1:
        while True:
            try:
                valor = float(input("Informe o valor do Depósito:"))
                break
            except ValueError:
                print("Digite apenas números.")
            

        if valor > 0:
            saldo += valor
            extrato += f"Depósito:  R${valor:.2f}\n"
        else:
            print("Operação falhou! O valor informado é inválido.")

    elif opcao == 2:
        while True:
            try:
                valor = float(input("Informe o valor do saque:"))
                break
            except ValueError:
                print("Digite apenas números válidos.")
                
        
        excedeu_saldo = valor > saldo
        excedeu_limite = valor > limite
        excedeu_saques = numero_saques >= LIMITE_SAQUES  

        if excedeu_saldo:
            print(" Operação falhou! Você não tem saldo suficiente.")

        elif excedeu_limite:
            print("Operação falhou! O valor do saque excede o limite.")

        elif excedeu_saques:
            print("Operação falhou! Número máximo de saques excedido.")
        
        elif valor > 0:
            saldo -= valor
            extrato += f"Saque: R${valor:.2f}\n"
            numero_saques +=1

        else:
            print("Operação falhou! O valor informado é inválido.")
             

        
    elif opcao == 3:
        print("\n================ EXTRATO ================")
        print("Não foram realizadas movimentações." if not extrato else extrato)
        print(f"\nSaldo: R$ {saldo:.2f}")
        print("==========================================")

    elif opcao == 4:
           break
    else:
         print("Operação inválida, por favor selecione novamente a operação desejada.")