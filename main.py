import os

# Os chamados que estão aqui são para teste e não deve ficar na versão finalizada do projeto
chamados = [
    {
        "id": 1,
        "título": "Impressora não liga",
        "descrição": "A impressora do segundo andar parou de ligar depois da queda de energia de ontem à tarde.",
        "setor": "Financeiro",
        "status": "aberto",
    },
    {
        "id": 2,
        "título": "Sem acesso ao e-mail corporativo",
        "descrição": "Aparece erro de senha incorreta, mas a senha não foi alterada.",
        "setor": "RH",
        "status": "em andamento",
    },
    {
        "id": 3,
        "título": "Mouse com defeito",
        "descrição": "Clique falhando.",
        "setor": "TI",
        "status": "fechado",
    },
    {
        "id": 4,
        "título": "Computador reiniciando sozinho",
        "descrição": "Desde segunda-feira o computador da recepção reinicia sem aviso, às vezes duas ou três vezes por hora.",
        "setor": "Recepção",
        "status": "aberto",
    },
]


def titulo_inicial():
    print("Bem vindo(a) ao sistemas de chamados.\n")


def exibir_opções():
    print("1. Abrir chamado")
    print("2. Editar chamado")
    print("3. Acompanhar status do chamado")
    print("4. Ver lista de chamados")
    print("5. Apagar chamado")
    print("6. Sair\n")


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
            apagar_chamado_usuario()
        elif opcao_escolhida == 6:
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
    setor = input("\nEm qual setor da empresa se localiza esse problema? ")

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
    exibir_subtitulo("Edite seu chamado")
    id_chamado = int(input("Qual o ID do seu chamado? "))

    chamado_localizado = False

    for chamado in chamados:
        if id_chamado == chamado["id"]:
            chamado_localizado = True
            if chamado["status"] == "aberto":
                print(
                    f"Aqui está seu chamado!\nID: {chamado['id']} | Título: {chamado['título']} | Descrição: {chamado['descrição']} | Setor: {chamado['setor']} | Status: {chamado['status']}"
                )
                print("\nO que você gostaria de editar no seu chamado?\n")
                print("1. Título\n")
                print("2. Descrição\n")
                print("3. Setor\n")
                print("0. Cancelar\n")

                opcao_edicao = int(input("Escolha uma das opções acima: "))

                if opcao_edicao == 1:
                    editar_titulo_chamado_usuario(chamado)
                elif opcao_edicao == 2:
                    editar_descricao_chamado_usuario(chamado)
                elif opcao_edicao == 3:
                    editar_setor_chamado_usuario(chamado)
                elif opcao_edicao == 0:
                    main()
            else:
                print(
                    f"O chamado com o ID {chamado['id']} está {chamado['status']} e não é possivel editá-lo"
                )
    if not chamado_localizado:
        print("Nenhum chamado econtrado com esse ID.")
        tentar_novamente = input(
            "\nPressione 0 para tentar novamente ou 1 para voltar ao menu: "
        )
        if tentar_novamente == "0":
            acompanhar_status_chamado()
            return
        elif tentar_novamente == "1":
            main()

    voltar_ao_menu()


def apagar_chamado_usuario():
    exibir_subtitulo("Apagar chamado aberto")
    print("Essa função do projeto ainda está em desenvolvimento.\n")
    voltar_ao_menu()


def editar_titulo_chamado_usuario(chamado):
    exibir_subtitulo("O que você gostaria de editar no título do seu chamado")

    print(f"\nesse é o título do seu chamado atualmente: {chamado['título']}")

    novo_titulo = input("\nQual o novo título do seu chamado? ").strip()

    if not novo_titulo:
        print("\nNenhum título foi digitado. O título não foi alterado.")
        return

    chamado["título"] = novo_titulo
    print(f"\n Título alterado com sucesso para: {chamado['título']}")


def editar_descricao_chamado_usuario(chamado):
    exibir_subtitulo("O que você gostaria de alterar na sua descrição")

    print(f"\nesse é a descrição atual do seu chamado: {chamado['descrição']}")

    nova_descricao = input("escreva sua nova descrição: ")

    if not nova_descricao:
        print("Nenhuma descrição foi digitada. Sua descrição não foi alterada.")
        return

    chamado["descrição"] = nova_descricao
    print(f"\nDescrição alterada com sucesso para: {chamado['descrição']}")


def editar_setor_chamado_usuario(chamado):
    exibir_subtitulo("Edite o setor do seu chamado")

    print(f"\nO setor atual do seu chamado é {chamado['setor']}")

    novo_setor = input("\nDigite o seu novo setor: ")

    if not novo_setor:
        print("Nenhum setor foi digitado. O setor do seu chamado não foi alterado.")
        return

    chamado["setor"] = novo_setor
    print(f"\nSetor alterado com sucesso para: {chamado['setor']}")


def acompanhar_status_chamado():
    exibir_subtitulo("Acompanhe o status do seu chamado")
    id_busca_chamado = int(
        input("\nDigite o ID seu Chamado ou digite 0 para voltar ao menu: ")
    )
    print(f"Você digitou {id_busca_chamado}\n")

    if id_busca_chamado == 0:
        main()
        return

    chamado_encontrado = False

    for chamado in chamados:
        if id_busca_chamado == chamado["id"]:
            print(
                f"Problema: {chamado['título']} | Descrição: {chamado['descrição']}\nSetor: {chamado['setor']} | Status do chamado: {chamado['status']}"
            )
            chamado_encontrado = True

    if not chamado_encontrado:
        print(
            "\nNenhum chamado aberto com esse ID! tente novamente ou retorne ao menu."
        )
        tentar_novamente = input(
            "\nPressione 0 para tentar novamente ou 1 para voltar para o menu: "
        )
        if tentar_novamente == "0":
            acompanhar_status_chamado()
            return
        elif tentar_novamente == "1":
            main()

    voltar_ao_menu()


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
    voltar_menu = input("\nPressione 1 para voltar ao menu inicial: ")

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
