import json

class Cliente:
    __arquivo = "cliente.json"

    def __init__(self, id, nome, divida, juros,dia):
        self.__id = id
        self.__nome = nome
        self.__divida = divida
        self.__juros = juros
        self.__dia= dia

    @classmethod
    def cadastrar(cls):
        print("Informe os dados do cliente:")
        id = input("ID: ")
        nome = input("Nome: ")
        divida = float(input("Valor da dívida inicial (R$): "))
        juros = float(input("Taxa de juros (% ao mês): "))
        dia = input("""Data do Empréstimo EX:99-99-9999
                    """)
        
        cliente = {
            "id": id,
            "nome": nome,
            "divida": divida,
            "juros": juros,
            "dia": dia
        }

        with open(cls.__arquivo, "r", encoding="utf-8") as arquivo:
            dados = json.load(arquivo)

        with open(cls.__arquivo, "w", encoding="utf-8") as arquivo:
            dados.append(cliente)
            json.dump(dados, arquivo, indent=4)
            print("✅ Cliente cadastrado com sucesso!")

        input("Pressione Enter para continuar...")

    @classmethod
    def listar(cls):
        with open(cls.__arquivo, "r", encoding="utf-8") as arquivo:
            clientes = json.load(arquivo)
            print("\033[34mClientes cadastrados:\033[0m")
            for cliente in clientes:
                print(f"ID: {cliente['id']} | Nome: {cliente['nome']} | Dívida: R${cliente['divida']:.2f} | Juros: {cliente['juros']}% | Data: {cliente['dia']}")
            if not clientes:
                print("Nenhum cliente cadastrado.")

        input("Pressione Enter para continuar...")

    @classmethod
    def emprestar(cls, id, valor):
        with open(cls.__arquivo, "r", encoding="utf-8") as arquivo:
            clientes = json.load(arquivo)

        achou = False
        for cliente in clientes:
            if cliente["id"] == id:
                cliente["divida"] += valor
                achou = True
                print(f"💰 Empréstimo de R${valor:.2f} registrado para {cliente['nome']}.")
                break

        if not achou:
            print("❌ Cliente não encontrado.")

        with open(cls.__arquivo, "w", encoding="utf-8") as arquivo:
            json.dump(clientes, arquivo, indent=4)

    @classmethod
    def pagar(cls, id, valor):
        with open(cls.__arquivo, "r", encoding="utf-8") as arquivo:
            clientes = json.load(arquivo)

        achou = False
        for cliente in clientes:
            if cliente["id"] == id:
                if valor >= cliente["divida"]:
                    print(f"✅ {cliente['nome']} quitou a dívida!")
                    cliente["divida"] = 0
                else:
                    cliente["divida"] -= valor
                    print(f"💵 Pagamento de R${valor:.2f} realizado. Nova dívida: R${cliente['divida']:.2f}")
                achou = True
                break

        if not achou:
            print("❌ Cliente não encontrado.")

        with open(cls.__arquivo, "w", encoding="utf-8") as arquivo:
            json.dump(clientes, arquivo, indent=4)
