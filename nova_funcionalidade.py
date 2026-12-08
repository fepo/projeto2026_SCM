# -*- coding: utf-8 -*-
"""Nova funcionalidade: resumo de pendências por prioridade para o time de operações."""

from app import PRIORIDADES_VALIDAS, atualizar_status, registrar_solicitacao


def gerar_resumo_pendencias(solicitacoes):
    """Agrupa solicitações não concluídas por nível de prioridade."""
    resumo = {prioridade: [] for prioridade in PRIORIDADES_VALIDAS}
    for item in solicitacoes:
        if item["status"] != "concluida":
            resumo[item["prioridade"]].append(item)
    return resumo


def imprimir_relatorio_pendencias(solicitacoes):
    """Imprime relatório consolidado de pendências ordenado por prioridade."""
    resumo = gerar_resumo_pendencias(solicitacoes)
    print("=== RELATORIO DE PENDENCIAS POR PRIORIDADE ===")
    for prioridade in PRIORIDADES_VALIDAS:
        itens = resumo[prioridade]
        print(f"Prioridade {prioridade.upper()}: {len(itens)} pendencia(s)")
        for item in itens:
            print(f"  - #{item['id']} {item['titulo']} ({item['status']})")


def main():
    """Demonstra a integração do novo módulo com app.py."""
    fila = []
    registrar_solicitacao(fila, "Ajustar relatorio de estoque", "Ana", "alta")
    registrar_solicitacao(fila, "Integrar alerta de pedidos", "Carlos", "media")
    registrar_solicitacao(fila, "Padronizar logs de entrega", "Marina", "baixa")
    atualizar_status(fila, 2, "concluida", "Carlos")
    imprimir_relatorio_pendencias(fila)


if __name__ == "__main__":
    main()
