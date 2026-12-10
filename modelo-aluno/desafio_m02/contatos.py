"""Funções do gerenciador de contatos (Desafio do Módulo 02)."""
"""Módulo com as funções da agenda de contatos."""


def pegar_nome(contato):
    """Retorna o nome do contato em minúsculas para ordenação."""
    return contato["nome"].lower()


def cadastrar(agenda, nome, telefone, email=""):
    """Cadastra um novo contato se o nome não for vazio nem repetido."""
    nome_limpo = nome.strip()
    if nome_limpo == "":
        return False

    for contato_existente in agenda:
        if contato_existente["nome"].lower() == nome_limpo.lower():
            return False

    novo_contato = {
        "nome": nome_limpo,
        "telefone": telefone,
        "email": email,
    }
    agenda.append(novo_contato)
    return True


def listar(agenda):
    """Retorna a lista de contatos em ordem alfabética."""
    return sorted(agenda, key=pegar_nome)


def buscar(agenda, termo_busca):
    """Busca contatos que contenham o termo no nome."""
    termo_minusculo = termo_busca.lower()
    return [
        contato for contato in agenda if termo_minusculo in contato["nome"].lower()
    ]


def editar(agenda, nome_alvo, **novos_dados):
    """Edita telefone e/ou e-mail de um contato existente."""
    for contato in agenda:
        if contato["nome"].lower() == nome_alvo.lower():
            if novos_dados.get("telefone"):
                contato["telefone"] = novos_dados["telefone"]
            if novos_dados.get("email"):
                contato["email"] = novos_dados["email"]
            return True
    return False


def excluir(agenda, nome_alvo):
    """Exclui um contato pelo nome e retorna a nova lista (ou None se não achar)."""
    for contato in agenda:
        if contato["nome"].lower() == nome_alvo.lower():
            return [
                item for item in agenda if item["nome"].lower() != nome_alvo.lower()
            ]
    return None


if __name__ == "__main__":
    agenda_teste = []
    print("Cadastro Ana:", cadastrar(agenda_teste, "Ana", "1111-1111"))
    print("Cadastro duplicado:", cadastrar(agenda_teste, "ana", "2222-2222"))
    print("Cadastro vazio:", cadastrar(agenda_teste, "", "3333-3333"))
    print("Listar:", listar(agenda_teste))
    print("Buscar 'an':", buscar(agenda_teste, "an"))
    print("Editar Ana:", editar(agenda_teste, "Ana", telefone="9999-9999", email=""))
    print("Excluir Ana:", excluir(agenda_teste, "Ana"))
