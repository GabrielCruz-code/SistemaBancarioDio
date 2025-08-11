import time

menu = '''

======= Sistema bancário =======

 (D) Depositar
 (S) Sacar
 (E) Estrato
 (Q) Sair

================================
'''

saldo = 0
limite = 500
extrato = ""
numero_saques = 0
LIMITE_SAQUE = 3


while True:

    print(menu)
    opcao = input("=> ")


    if opcao == "d":
        print("Depósito")
        valor = float(input("Digite o valor do depósito: "))

        if valor <= 0:
            print("Valor inserido para depósito invalido, repita a operação")

        else:
            saldo += valor
            extrato += f"Deposito: R$ {valor:.2f}\n"
            print(f"Deposito realizado no valor de R${valor:.2f}")



    elif opcao == "s":

        valor = float(input("Informe o valor do saque: "))

        excedeu_saldo = valor > saldo

        excedeu_limite = valor > limite

        excedeu_saques = numero_saques >= LIMITE_SAQUE

        if excedeu_saldo:

            print("Operação falhou! Você não tem saldo suficiente.")


        elif excedeu_limite:

            print("Operação falhou! O valor do saque excede o limite.")


        elif excedeu_saques:

            print("Operação falhou! Número máximo de saques excedido.")


        elif valor > 0:

            saldo -= valor

            extrato += f"Saque: R$ {valor:.2f}\n"

            numero_saques += 1


        else:

            print("Operação falhou! O valor informado é inválido.")




    elif opcao == "e":
        print(" ----------- Estrato -----------")
        print("Não foram realizadas movimentações." if not extrato else extrato)
        print(f"\nSaldo R$ {saldo:.2f}\n")
        print("----------------------------------")





    elif opcao == "q":
        print("Saindo do sistema...")
        time.sleep(1)
        break



    else:
        print("Opção invalida, por favor selecione novamente a operação desejada")




















