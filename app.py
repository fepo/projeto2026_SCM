# -*- coding: utf-8 -*-
"""Módulo de gestão de solicitações do time de operações com controle de prioridade."""

PRIORIDADES_VALIDAS = ("alta", "media", "baixa")
STATUS_VALIDOS = ("aberta", "em_andamento", "concluida")


def registrar_solicitacao(solicitacoes, titulo, responsavel, prioridade="media"):
    """Adiciona uma nova solicitação validando a prioridade informada."""
    prioridade_norm = prioridade.strip().lower()
    if prioridade_norm not in PRIORIDADES_VALIDAS:
        raise ValueError(
            f"Prioridade invalida '{prioridade}'. Use: {', '.join(PRIORIDADES_VALIDAS)}."
        )

    item = {
        "id": len(solicitacoes) + 1,
        "titulo": titulo.strip(),
        "responsavel": responsavel.strip(),
        "prioridade": prioridade_norm,
        "status": "aberta",
        "historico": ["Solicitacao criada com status 'aberta'."],
    }
    solicitacoes.append(item)
    return item


def atualizar_status(solicitacoes, item_id, novo_status, autor):
    """Atualiza o status de uma solicitação e registra o evento no histórico."""
    status_norm = novo_status.strip().lower()
    if status_norm not in STATUS_VALIDOS:
        raise ValueError(
            f"Status invalido '{novo_status}'. Use: {', '.join(STATUS_VALIDOS)}."
        )

    for item in solicitacoes:
        if item["id"] == item_id:
            anterior = item["status"]
            item["status"] = status_norm
            item["historico"].append(
                f"Status alterado de '{anterior}' para '{status_norm}' por {autor}."
            )
            return item

    raise LookupError(f"Solicitacao #{item_id} nao encontrada.")


def listar_solicitacoes(solicitacoes):
    """Exibe as solicitações registradas com prioridade e último evento."""
    for item in solicitacoes:
        print(
            f"#{item['id']} | [{item['prioridade'].upper()}] {item['titulo']} | "
            f"Resp.: {item['responsavel']} | Status: {item['status']}"
        )


def main():
    """Executa fluxo atualizado atendendo às demandas de operações."""
    fila = []
    registrar_solicitacao(fila, "Ajustar relatorio de estoque", "Ana", "alta")
    registrar_solicitacao(fila, "Integrar alerta de pedidos", "Carlos", "media")
    atualizar_status(fila, 1, "em_andamento", "Felipe Marchio")

    print("=== SOLICITACOES DE OPERACOES (ATUALIZADO) ===")
    listar_solicitacoes(fila)
    print("Ultimo evento #1:", fila[0]["historico"][-1])


if __name__ == "__main__":
    main()
