from collections import deque
from database import conectar
import datetime

def carregar_fila():
    conn = conectar()
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM pedidos WHERE status_atual = 'aprovado' ORDER BY data_pagamento ASC")
    pedidos = cursor.fetchall()
    conn.close()
    return deque(pedidos)

def aprovar_orcamento(pedido_id, valor):
    conn = conectar()
    cursor = conn.cursor()
    agora = datetime.datetime.now().isoformat()
    cursor.execute("UPDATE pedidos SET status_atual = 'aprovado', orcamento = ?, data_pagamento = ? WHERE id = ?", (valor, agora, pedido_id))
    conn.commit()
    conn.close()

def iniciar_conserto(fila_atual):
    if fila_atual:
        pedido = fila_atual.popleft()
        return pedido
    return None