# -*- coding: utf-8 -*-
"""Módulo inicial para registro de solicitações do time de operações."""


def registrar_solicitacao(solicitacoes, titulo, responsavel):
    """Adiciona uma nova solicitação à lista em memória."""
    item = {
        "id": len(solicitacoes) + 1,
        "titulo": titulo.strip(),
        "responsavel": responsavel.strip(),
        "status": "aberta",
    }
    solicitacoes.append(item)
    return item


def listar_solicitacoes(solicitacoes):
    """Exibe as solicitações registradas."""
    for item in solicitacoes:
        print(
            f"#{item['id']} | {item['titulo']} | "
            f"Resp.: {item['responsavel']} | Status: {item['status']}"
        )


def main():
    """Executa fluxo inicial de demonstração."""
    fila = []
    registrar_solicitacao(fila, "Ajustar relatorio de estoque", "Ana")
    registrar_solicitacao(fila, "Integrar alerta de pedidos", "Carlos")
    print("=== SOLICITACOES DE OPERACOES ===")
    listar_solicitacoes(fila)


if __name__ == "__main__":
    main()
