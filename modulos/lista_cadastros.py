from database import conectar

def cadastrar_sapateiro(nome, telefone):
    conn = conectar()
    cursor = conn.cursor()
    cursor.execute("INSERT INTO sapateiros (nome, telefone) VALUES (?, ?)", (nome, telefone))
    conn.commit()
    sapateiro_id = cursor.lastrowid
    conn.close()
    return sapateiro_id

def cadastrar_servico(nome, preco_base):
    conn = conectar()
    cursor = conn.cursor()
    cursor.execute("INSERT INTO servicos (nome, preco_base) VALUES (?, ?)", (nome, preco_base))
    conn.commit()
    servico_id = cursor.lastrowid
    conn.close()
    return servico_id

def cadastrar_cliente(nome, telefone, endereco):
    conn = conectar()
    cursor = conn.cursor()
    cursor.execute("INSERT INTO clientes (nome, telefone, endereco) VALUES (?, ?, ?)", (nome, telefone, endereco))
    conn.commit()
    cliente_id = cursor.lastrowid
    conn.close()
    return cliente_id

def criar_ordem_servico(cliente_id, sapateiro_id, servico_id, descricao, defeito):
    conn = conectar()
    cursor = conn.cursor()
    cursor.execute('''
        INSERT INTO pedidos (cliente_id, sapateiro_id, servico_id, descricao_calcado, defeito_relatado) 
        VALUES (?, ?, ?, ?, ?)
    ''', (cliente_id, sapateiro_id, servico_id, descricao, defeito))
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