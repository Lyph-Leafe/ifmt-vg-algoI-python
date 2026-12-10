armazenamento.py

"""Módulo responsável por salvar, carregar e fazer backup da agenda em JSON."""

import json
from pathlib import Path

PASTA_DADOS = Path("dados")
ARQUIVO_CONTATOS = PASTA_DADOS / "contatos.json"
ARQUIVO_BACKUP = PASTA_DADOS / "contatos_backup.json"


def salvar(agenda):
    """Faz backup do arquivo atual (se estiver válido) e salva a agenda em JSON."""
    PASTA_DADOS.mkdir(exist_ok=True)

    if ARQUIVO_CONTATOS.exists():
        try:
            with open(ARQUIVO_CONTATOS, "r", encoding="utf-8") as arquivo:
                json.load(arquivo)
            texto_atual = ARQUIVO_CONTATOS.read_text(encoding="utf-8")
            ARQUIVO_BACKUP.write_text(texto_atual, encoding="utf-8")
        except json.JSONDecodeError:
            pass

    with open(ARQUIVO_CONTATOS, "w", encoding="utf-8") as arquivo:
        json.dump(agenda, arquivo, ensure_ascii=False, indent=2)


def carregar():
    """Carrega os contatos do JSON ou recupera do backup se o principal falhar."""
    if not ARQUIVO_CONTATOS.exists() and not ARQUIVO_BACKUP.exists():
        print("Nenhum contato salvo ainda. Começando com a agenda vazia.")
        return []

    if ARQUIVO_CONTATOS.exists():
        try:
            with open(ARQUIVO_CONTATOS, "r", encoding="utf-8") as arquivo:
                agenda = json.load(arquivo)
            print(f"{len(agenda)} contato(s) carregado(s) de {ARQUIVO_CONTATOS}.")
            return agenda
        except json.JSONDecodeError:
            print(f"Atenção: {ARQUIVO_CONTATOS} está estragado.")

    if ARQUIVO_BACKUP.exists():
        try:
            with open(ARQUIVO_BACKUP, "r", encoding="utf-8") as arquivo:
                agenda = json.load(arquivo)
            print(f"Recuperei {len(agenda)} contato(s) do backup.")
            return agenda
        except json.JSONDecodeError:
            print("Atenção: o backup também está estragado. Começando com a agenda vazia.")
            return []

    print("Nenhum backup encontrado. Começando com a agenda vazia.")
    return []
