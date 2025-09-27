import os
from cliente import Cliente

def menu():
    while True:
        os.system("clear")  # limpar terminal

        print("""
        __________________________________________________________
                 💲\033[91mSISTEMA DE COBRANÇA DO AGIOTA\033[0m💲
        ___________________________MENU__________________________
              
          1️⃣  - \033[94mCadastrar Cliente\033[0m
          2️⃣  - \033[94mListar Clientes\033[0m
          3️⃣  - \033[94mRegistrar Empréstimo\033[0m
          4️⃣  -\033[94m Registrar Pagamento\033[0m
          0️⃣  - \033[91mSair\033[0m
        __________________________________________________________
        """)

        OP = input("Escolha uma opção: ")

        if OP == "1":
            Cliente.cadastrar()

        elif OP == "2":
            Cliente.listar()

        elif OP == "3":
            id = input("ID do cliente: ")
            valor = float(input("Valor do empréstimo: R$ "))
            Cliente.emprestar(id, valor)

        elif OP == "4":
            id = input("ID do cliente: ")
            valor = float(input("Valor do pagamento: R$ "))
            Cliente.pagar(id, valor)

        elif OP == "0":
            print("Saindo...")
            break
        else:
            print("❌ Opção inválida, tente novamente.")

if __name__ == "__main__":
    menu()