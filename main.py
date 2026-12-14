import os

chamados = []


def titulo_inicial():
    print("Bem vindo(a) ao sistemas de chamados.\n")


def exibir_opções():
    print("1. Abrir chamado")
    print("2. Editar chamado")
    print("3. Acompanhar status do chamado")
    print("4. Ver minha lista de chamados")
    print("5. Sair\n")


def escolher_opção():

    try:
        opcao_escolhida = int(input("Escolha uma das opções acima: "))

        if opcao_escolhida == 1:
            abrir_chamado()
        elif opcao_escolhida == 2:
            editar_chamado()
        elif opcao_escolhida == 3:
            acompanhar_status_chamado()
        elif opcao_escolhida == 4:
            ver_lista_chamado()
        elif opcao_escolhida == 5:
            finalizar_programa()
        else:
            opcao_invalida()
    except Exception as e:
        print(f"Erro encontrado: {e}")
        voltar_ao_menu()


def abrir_chamado():
    exibir_subtitulo("Abrir chamado")
    titulo = input("Título do chamado: ")
    descricao = input("Descrição do problema: ")
    setor = input("Em qual setor da empresa se localiza esse problema?: ")

    chamado = {
        "id": len(chamados) + 1,
        "titulo": titulo,
        "descricao": descricao,
        "setor": setor,
        "status": "aberto",
    }
    chamados.append(chamado)

    print(f"\nChamado #{chamado['id']} aberto com sucesso!")
    voltar_ao_menu()


def editar_chamado():
    pass


def acompanhar_status_chamado():
    pass


def ver_lista_chamado():
    pass


def finalizar_programa():
    os.system("cls")
    print("Saindo do sistemas...")


def opcao_invalida():
    print("opção inválida!\n")
    voltar_ao_menu()


def voltar_ao_menu():
    voltar_menu = input("\n Pressione 1 para voltar ao menu inicial: ")

    if voltar_menu == "1":
        main()
    else:
        opcao_invalida()


def exibir_subtitulo(texto):

    os.system("cls")
    linha = "*" * (len(texto))
    print(linha)
    print(texto)
    print(linha)
    print()


def main():
    os.system("cls")
    titulo_inicial()
    exibir_opções()
    escolher_opção()


if __name__ == "__main__":
    main()
