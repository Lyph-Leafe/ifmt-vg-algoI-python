"""Menu principal da agenda de contatos com persistência em JSON."""

import armazenamento
import contatos
import entrada


def mostrar(lista_contatos):
    """Imprime os contatos numerados."""
    if not lista_contatos:
        print("Nenhum contato encontrado.")
        return

    for numero, contato in enumerate(lista_contatos, start=1):
        print(f"{numero}. {contato['nome']} | {contato['telefone']} | {contato['email']}")


def main():
    """Roda o menu da agenda."""
    print("=== AGENDA PY ===")
    agenda = armazenamento.carregar()

    while True:
        print("1-Cadastrar 2-Listar 3-Buscar 4-Editar 5-Excluir 0-Sair")
        opcao = entrada.ler_opcao_menu()

        if opcao == 1:
            nome = entrada.ler_texto_obrigatorio("Nome: ")
            telefone = entrada.ler_texto_obrigatorio("Telefone: ")
            email = entrada.ler_email("E-mail (Enter pula): ")

            if contatos.cadastrar(agenda, nome, telefone, email):
                print(f"{nome} cadastrado(a)!")
                armazenamento.salvar(agenda)
                print("(salvo)")
            else:
                print(f"Já existe um contato chamado {nome}.")

        elif opcao == 2:
            contatos_ordenados = contatos.listar(agenda)
            mostrar(contatos_ordenados)

        elif opcao == 3:
            termo_busca = entrada.ler_texto_obrigatorio("Buscar por: ")
            contatos_encontrados = contatos.buscar(agenda, termo_busca)
            mostrar(contatos_encontrados)

        elif opcao == 4:
            nome_alvo = entrada.ler_texto_obrigatorio("Nome do contato para editar: ")
            novo_telefone = input("Novo telefone (Enter mantém): ").strip()
            novo_email = entrada.ler_email("Novo e-mail (Enter mantém): ", permitir_vazio=True)

            if contatos.editar(agenda, nome_alvo, telefone=novo_telefone, email=novo_email):
                print("Contato atualizado!")
                armazenamento.salvar(agenda)
                print("(salvo)")
            else:
                print(f"Contato {nome_alvo} não encontrado.")

        elif opcao == 5:
            nome_alvo = entrada.ler_texto_obrigatorio("Nome do contato para excluir: ")
            nova_agenda = contatos.excluir(agenda, nome_alvo)

            if nova_agenda is not None:
                agenda = nova_agenda
                print(f"{nome_alvo} excluído(a)!")
                armazenamento.salvar(agenda)
                print("(salvo)")
            else:
                print(f"Contato {nome_alvo} não encontrado.")

        elif opcao == 0:
            print(f"Até mais! {len(agenda)} contato(s) guardado(s) em {armazenamento.ARQUIVO_CONTATOS}.")
            break


if __name__ == "__main__":
    main()
