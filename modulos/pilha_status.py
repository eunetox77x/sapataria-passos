from database import conectar


def atualizar_status(pedido_id, novo_status):
    conn = conectar()
    cursor = conn.cursor()
    cursor.execute("INSERT INTO historico_status (pedido_id, status) VALUES (?, ?)", (pedido_id, novo_status))
    cursor.execute("UPDATE pedidos SET status_atual = ? WHERE id = ?", (novo_status, pedido_id))
    conn.commit()
    conn.close()


def desfazer_ultimo_status(pedido_id):
    conn = conectar()
    cursor = conn.cursor()
    # A ordenação agora é pelo 'id' para garantir o LIFO perfeito
    cursor.execute("SELECT id, status FROM historico_status WHERE pedido_id = ? ORDER BY id DESC LIMIT 2", (pedido_id,))
    historico = cursor.fetchall()

    if len(historico) > 0:
        ultimo_id = historico[0][0]
        cursor.execute("DELETE FROM historico_status WHERE id = ?", (ultimo_id,))

        status_anterior = historico[1][1] if len(historico) > 1 else 'recebido'
        cursor.execute("UPDATE pedidos SET status_atual = ? WHERE id = ?", (status_anterior, pedido_id))

        conn.commit()
    conn.close()


def consultar_status_atual(pedido_id):
    conn = conectar()
    cursor = conn.cursor()
    # A ordenação agora é pelo 'id'
    cursor.execute("SELECT status FROM historico_status WHERE pedido_id = ? ORDER BY id DESC LIMIT 1", (pedido_id,))
    status = cursor.fetchone()
    conn.close()
    return status[0] if status else 'recebido'