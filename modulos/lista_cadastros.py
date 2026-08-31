from database import conectar

def cadastrar_cliente(nome, telefone, endereco):
    conn = conectar()
    cursor = conn.cursor()
    cursor.execute("INSERT INTO clientes (nome, telefone, endereco) VALUES (?, ?, ?)", (nome, telefone, endereco))
    conn.commit()
    cliente_id = cursor.lastrowid
    conn.close()
    return cliente_id

def cadastrar_pedido(cliente_id, descricao, defeito):
    conn = conectar()
    cursor = conn.cursor()
    cursor.execute("INSERT INTO pedidos (cliente_id, descricao_calcado, defeito_relatado) VALUES (?, ?, ?)", (cliente_id, descricao, defeito))
    conn.commit()
    pedido_id = cursor.lastrowid
    conn.close()
    return pedido_id

def buscar_pedidos_cliente(cliente_id):
    conn = conectar()
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM pedidos WHERE cliente_id = ?", (cliente_id,))
    pedidos = cursor.fetchall()
    conn.close()
    return pedidos