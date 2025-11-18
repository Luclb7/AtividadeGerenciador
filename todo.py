import sqlite3
from datetime import datetime

DB_NAME = "tarefas.db"

# -----------------------------
# Inicialização do banco
# -----------------------------
def inicializar_banco():
    conn = sqlite3.connect(DB_NAME)
    cur = conn.cursor()

    cur.execute("""
        CREATE TABLE IF NOT EXISTS tarefas (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            titulo TEXT NOT NULL,
            descricao TEXT,
            prioridade TEXT CHECK(prioridade IN ('baixa', 'media', 'alta')) NOT NULL,
            concluida INTEGER DEFAULT 0,
            data_criacao TEXT NOT NULL
        )
    """)

    conn.commit()
    conn.close()

# -----------------------------
# Funções CRUD
# -----------------------------

def adicionar_tarefa():
    titulo = input("Título da tarefa: ")
    descricao = input("Descrição: ")
    prioridade = input("Prioridade (baixa / media / alta): ").lower()

    if prioridade not in ["baixa", "media", "alta"]:
        print("Prioridade inválida.")
        return

    data = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    conn = sqlite3.connect(DB_NAME)
    cur = conn.cursor()
    cur.execute("""
        INSERT INTO tarefas (titulo, descricao, prioridade, concluida, data_criacao)
        VALUES (?, ?, ?, 0, ?)
    """, (titulo, descricao, prioridade, data))
    conn.commit()
    conn.close()

    print("✔ Tarefa adicionada com sucesso!")

def listar_tarefas():
    print("\n--- FILTROS ---")
    print("1 - Sem filtro")
    print("2 - Filtrar por prioridade")
    print("3 - Filtrar por status (concluída/pendente)")
    op = input("Escolha: ")

    query = "SELECT * FROM tarefas"
    params = []

    if op == "2":
        pr = input("Prioridade (baixa / media / alta): ").lower()
        query += " WHERE prioridade = ?"
        params.append(pr)

    elif op == "3":
        st = input("Status (1 = concluída, 0 = pendente): ")
        query += " WHERE concluida = ?"
        params.append(st)

    conn = sqlite3.connect(DB_NAME)
    cur = conn.cursor()

    cur.execute(query, params)
    tarefas = cur.fetchall()
    conn.close()

    print("\n====== LISTA DE TAREFAS ======\n")
    for t in tarefas:
        status = "✔" if t[4] == 1 else "✗"
        print(f"""
ID: {t[0]}
Título: {t[1]}
Descrição: {t[2]}
Prioridade: {t[3]}
Status: {status}
Criada em: {t[5]}
-------------------------------
""")

def concluir_tarefa():
    id_tarefa = input("ID da tarefa a concluir: ")

    conn = sqlite3.connect(DB_NAME)
    cur = conn.cursor()

    cur.execute("UPDATE tarefas SET concluida = 1 WHERE id = ?", (id_tarefa,))
    conn.commit()

    if cur.rowcount == 0:
        print("❌ Tarefa não encontrada.")
    else:
        print("✔ Tarefa marcada como concluída!")

    conn.close()

def excluir_tarefa():
    id_tarefa = input("ID da tarefa a excluir: ")

    conn = sqlite3.connect(DB_NAME)
    cur = conn.cursor()

    cur.execute("DELETE FROM tarefas WHERE id = ?", (id_tarefa,))
    conn.commit()

    if cur.rowcount == 0:
        print("❌ Tarefa não encontrada.")
    else:
        print("✔ Tarefa excluída com sucesso!")

    conn.close()

# -----------------------------
# Menu principal
# -----------------------------

def menu():
    while True:
        print("""
==============================
     GERENCIADOR DE TAREFAS
==============================
1 - Adicionar nova tarefa
2 - Listar tarefas
3 - Marcar tarefa como concluída
4 - Excluir tarefa
5 - Sair
""")

        op = input("Escolha uma opção: ")

        if op == "1":
            adicionar_tarefa()
        elif op == "2":
            listar_tarefas()
        elif op == "3":
            concluir_tarefa()
        elif op == "4":
            excluir_tarefa()
        elif op == "5":
            print("Saindo...")
            break
        else:
            print("Opção inválida!")

# -----------------------------
# Execução
# -----------------------------
if __name__ == "__main__":
    inicializar_banco()
    menu()
