"""Menu do gerenciador de contatos (Desafio do Módulo 02)."""
import contatos
"""Menu principal da agenda de contatos."""

def mostrar(lista_contatos):
    """Imprime os contatos numerados."""
    if not lista_contatos:
        print("Nenhum contato encontrado.")
        return

    for numero, contato in enumerate(lista_contatos, start=1):
        print(f"{numero}. {contato['nome']} | {contato['telefone']} | {contato['email']}")


def main():
    """Roda o menu da agenda."""
    agenda = []
    print("=== AGENDA PY ===")

    while True:
        print("1-Cadastrar 2-Listar 3-Buscar 4-Editar 5-Excluir 0-Sair")
        opcao = input("Opção: ")

        if opcao == "1":
            nome = input("Nome: ")
            telefone = input("Telefone: ")
            email = input("E-mail (Enter pula): ")

            if contatos.cadastrar(agenda, nome, telefone, email):
                print(f"{nome} cadastrado(a)!")
            elif nome.strip() == "":
                print("Nome não pode ser vazio.")
            else:
                print(f"Já existe um contato chamado {nome}.")

        elif opcao == "2":
            contatos_ordenados = contatos.listar(agenda)
            mostrar(contatos_ordenados)

        elif opcao == "3":
            termo_busca = input("Buscar por: ")
            contatos_encontrados = contatos.buscar(agenda, termo_busca)
            mostrar(contatos_encontrados)

        elif opcao == "4":
            nome_alvo = input("Nome do contato para editar: ")
            novo_telefone = input("Novo telefone (Enter mantém): ")
            novo_email = input("Novo e-mail (Enter mantém): ")

            if contatos.editar(agenda, nome_alvo, telefone=novo_telefone, email=novo_email):
                print("Contato atualizado!")
            else:
                print(f"Contato {nome_alvo} não encontrado.")

        elif opcao == "5":
            nome_alvo = input("Nome do contato para excluir: ")
            nova_agenda = contatos.excluir(agenda, nome_alvo)

            if nova_agenda is not None:
                agenda = nova_agenda
                print(f"{nome_alvo} excluído(a)!")
            else:
                print(f"Contato {nome_alvo} não encontrado.")

        elif opcao == "0":
            print(f"Até mais! {len(agenda)} contato(s) na agenda (e eles somem ao fechar).")
            break

        else:
            print("Opção inválida.")


if __name__ == "__main__":
    main()
