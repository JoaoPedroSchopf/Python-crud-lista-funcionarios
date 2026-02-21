print('Bem-vindo a Empresa do João Pedro Schopf Verri')
# Lista de funcionários
lista_funcionarios = []

# Função para cadastrar
def cadastrar_funcionario():
    id = int(input("Digite o ID do funcionário: "))
    nome = input("Digite o nome do funcionário: ")
    setor = input("Digite o setor do funcionário: ")
    salario = input("Digite o salário do funcionário: ")
    funcionario = {"id": id, "nome": nome, "setor": setor, "salario": salario}
    lista_funcionarios.append(funcionario)
    print("Funcionário cadastrado!\n")

# Função para consultar
def consultar_funcionarios():
    while True:
        print("\n1 - Consultar Todos")
        print("2 - Consultar por ID")
        print("3 - Consultar por Setor")
        print("4 - Voltar")
        opcao = input("Escolha uma opção: ")

        if opcao == "1":
            for f in lista_funcionarios:
                print(f)
        elif opcao == "2":
            id = int(input("Digite o ID: "))
            for f in lista_funcionarios:
                if f["id"] == id:
                    print(f)
        elif opcao == "3":
            setor = input("Digite o setor: ")
            for f in lista_funcionarios:
                if f["setor"] == setor:
                    print(f)
        elif opcao == "4":
            break
        else:
            print("Opção inválida.")

# Função para remover
def remover_funcionario():
    id = int(input("Digite o ID do funcionário para remover: "))
    for f in lista_funcionarios:
        if f["id"] == id:
            lista_funcionarios.remove(f)
            print("Funcionário removido!\n")
            return
    print("ID não encontrado.\n")

# Menu principal
while True:
    print("Menu Principal")
    print("1 - Cadastrar Funcionário")
    print("2 - Consultar Funcionário")
    print("3 - Remover Funcionário")
    print("4 - Sair")
    opcao = input("Escolha uma opção: ")

    if opcao == "1":
        cadastrar_funcionario()
    elif opcao == "2":
        consultar_funcionarios()
    elif opcao == "3":
        remover_funcionario()
    elif opcao == "4":
        print("Programa encerrado.")
        break
    else:
        print("Opção inválida.\n")
