import sqlite3

def conectar():
    return sqlite3.connect('passos_sapataria.db')

def inicializar_banco():
    conn = conectar()
    cursor = conn.cursor()

    cursor.execute('''
        CREATE TABLE IF NOT EXISTS sapateiros (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            nome TEXT NOT NULL,
            telefone TEXT
        )
    ''')

    cursor.execute('''
        CREATE TABLE IF NOT EXISTS servicos (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            nome TEXT NOT NULL,
            preco_base REAL
        )
    ''')

    cursor.execute('''
        CREATE TABLE IF NOT EXISTS clientes (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            nome TEXT NOT NULL,
            telefone TEXT,
            endereco TEXT
        )
    ''')

    cursor.execute('''
        CREATE TABLE IF NOT EXISTS pedidos (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            cliente_id INTEGER,
            sapateiro_id INTEGER,
            servico_id INTEGER,
            descricao_calcado TEXT NOT NULL,
            defeito_relatado TEXT,
            orcamento REAL,
            status_atual TEXT DEFAULT 'recebido',
            data_pagamento DATETIME,
            FOREIGN KEY (cliente_id) REFERENCES clientes (id),
            FOREIGN KEY (sapateiro_id) REFERENCES sapateiros (id),
            FOREIGN KEY (servico_id) REFERENCES servicos (id)
        )
    ''')

    cursor.execute('''
        CREATE TABLE IF NOT EXISTS historico_status (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            pedido_id INTEGER,
            status TEXT NOT NULL,
            data_hora DATETIME DEFAULT CURRENT_TIMESTAMP,
            FOREIGN KEY (pedido_id) REFERENCES pedidos (id)
        )
    ''')

    conn.commit()
    conn.close()

if __name__ == '__main__':
    inicializar_banco()