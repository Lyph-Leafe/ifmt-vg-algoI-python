"""Módulo com funções de leitura e validação de entradas do usuário."""


def ler_opcao_menu():
    """Lê e valida a opção do menu (inteiro de 0 a 5)."""
    while True:
        texto = input("Opção: ").strip()
        try:
            opcao = int(texto)
            if 0 <= opcao <= 5:
                return opcao
            print("Opção inválida. Digite um número de 0 a 5.")
        except ValueError:
            print("Isso não é um número inteiro. Tente de novo.")


def ler_texto_obrigatorio(mensagem):
    """Repete a pergunta até o usuário digitar um texto não vazio."""
    while True:
        texto = input(mensagem).strip()
        if texto != "":
            return texto
        print("Este campo não pode ficar vazio. Tente de novo.")


def ler_email(mensagem, permitir_vazio=True):
    """Lê um e-mail validando a presença do '@' (aceita vazio se permitido)."""
    while True:
        email = input(mensagem).strip()
        if email == "" and permitir_vazio:
            return ""
        if "@" in email:
            return email
        print("E-mail inválido: falta o @.")
