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
    descricao = input("\nDescrição do problema: ")
    setor = input("\nEm qual setor da empresa se localiza esse problema?: ")

    chamado = {
        "id": len(chamados) + 1,
        "título": titulo,
        "descrição": descricao,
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
    exibir_subtitulo("Lista de chamados")

    if not chamados:
        print("Nenhum chamado aberto ainda.")
    else:
        print("Lista dos chamados\n")
        print(
            "Caso o título e a descrição do chamado sejam muito longos, eles aparecerão cortados.\n"
            "Para ver por completo, busque o chamado em 'Acompanhar status do chamado'.\n"
        )
        print(
            f"{'ID'.ljust(6)} | {'Título'.ljust(40)} | {'Descrição'.ljust(40)} | {'Setor'.ljust(25)} | {'Status'.ljust(12)}\n"
        )
        for chamado in chamados:
            titulo = chamado["título"]
            if len(titulo) > 40:
                titulo = titulo[:20] + "..."

            descricao = chamado["descrição"]
            if len(descricao) > 40:
                descricao = descricao[:20] + "..."

            print(
                f"{('#' + str(chamado['id'])).ljust(6)} | {titulo.ljust(40)} | {descricao.ljust(40)} | {chamado['setor'].ljust(25)} | {chamado['status'].ljust(12)}"
            )

    voltar_ao_menu()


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
