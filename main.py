import database
from modulos import lista_cadastros, fila_producao, pilha_status


def executar_sistema():
    database.inicializar_banco()

    cliente_id = lista_cadastros.cadastrar_cliente("Miguel Moreira Bispo Neto", "71999999999", "Lauro de Freitas")

    pedido_id = lista_cadastros.cadastrar_pedido(cliente_id, "Bota de Couro", "Sola descolada")

    pilha_status.atualizar_status(pedido_id, "recebido")

    pedidos = lista_cadastros.buscar_pedidos_cliente(cliente_id)
    print("Pedidos do cliente:", pedidos)

    pilha_status.atualizar_status(pedido_id, "em diagnóstico")
    pilha_status.atualizar_status(pedido_id, "aguardando aprovação")

    fila_producao.aprovar_orcamento(pedido_id, 150.00)

    fila = fila_producao.carregar_fila()
    print("Fila de produção atual:", list(fila))

    pedido_atual = fila_producao.iniciar_conserto(fila)
    if pedido_atual:
        pilha_status.atualizar_status(pedido_atual[0], "em conserto")

    print("Status antes do erro:", pilha_status.consultar_status_atual(pedido_id))

    pilha_status.atualizar_status(pedido_id, "enviado de volta")
    print("Status marcado errado:", pilha_status.consultar_status_atual(pedido_id))

    pilha_status.desfazer_ultimo_status(pedido_id)
    print("Status corrigido (LIFO):", pilha_status.consultar_status_atual(pedido_id))


if __name__ == '__main__':
    executar_sistema()