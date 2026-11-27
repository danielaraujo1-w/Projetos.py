# Sistema de Estacionamento

# Constantes
CAPACIDADE = 20
TARIFA_HORA = 8.00

# Variáveis do sistema
veiculos_estacionados = 0
faturamento = 0.0


def mostrar_menu():
    print("\n===== SISTEMA DE ESTACIONAMENTO =====")
    print("1 - Registrar entrada de veículo")
    print("2 - Registrar saída de veículo")
    print("3 - Consultar vagas disponíveis")
    print("4 - Consultar faturamento")
    print("0 - Sair")


def registrar_entrada():
    global veiculos_estacionados

    # Só pede a placa se houver vaga
    if veiculos_estacionados >= CAPACIDADE:
        print("Estacionamento lotado")
    else:
        placa = input("Digite a placa do veículo: ")
        veiculos_estacionados = veiculos_estacionados + 1
        print(f"Entrada do veículo {placa} registrada com sucesso!")


def registrar_saida():
    global veiculos_estacionados, faturamento

    # Impede a saída se o estacionamento estiver vazio
    if veiculos_estacionados <= 0:
        print("Não há veículos estacionados.")
    else:
        placa = input("Digite a placa do veículo: ")
        horas = int(input("Quantidade de horas estacionado: "))

        valor = horas * TARIFA_HORA

        veiculos_estacionados = veiculos_estacionados - 1
        faturamento = faturamento + valor

        print(f"Veículo {placa} - {horas} hora(s)")
        print(f"Valor a pagar: R$ {valor:.2f}")


def consultar_vagas():
    vagas_disponiveis = CAPACIDADE - veiculos_estacionados
    print(f"Capacidade total: {CAPACIDADE}")
    print(f"Veículos estacionados: {veiculos_estacionados}")
    print(f"Vagas disponíveis: {vagas_disponiveis}")


def consultar_faturamento():
    print(f"Faturamento total: R$ {faturamento:.2f}")


# Programa principal: o menu repete até o usuário escolher 0
opcao = ""
while opcao != "0":
    mostrar_menu()
    opcao = input("Escolha uma opção: ")

    if opcao == "1":
        registrar_entrada()
    elif opcao == "2":
        registrar_saida()
    elif opcao == "3":
        consultar_vagas()
    elif opcao == "4":
        consultar_faturamento()
    elif opcao == "0":
        print("Encerrando o programa. Até logo!")
    else:
        print("Opção inválida! Tente novamente.")
