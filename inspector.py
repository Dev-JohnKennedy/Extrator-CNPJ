import sqlite3

DB_FILE = 'base_receita.sqlite'

# NOVO: Palavras-chave que vamos procurar nos nomes das colunas
KEYWORDS = ['operadora', 'carrier', 'telecom', 'portabilidade', 'vivo']

print(f"--- INSPECIONANDO O BANCO DE DADOS: {DB_FILE} ---\n")

# Lista para armazenar as colunas suspeitas que encontrarmos
found_columns = []

try:
    # Conecta ao banco de dados
    conn = sqlite3.connect(DB_FILE)
    cursor = conn.cursor()

    # 1. Lista todas as tabelas no banco de dados
    cursor.execute("SELECT name FROM sqlite_master WHERE type='table';")
    tables = cursor.fetchall()

    if not tables:
        print("Nenhuma tabela encontrada neste banco de dados.")
    else:
        print("Tabelas encontradas:")
        table_names = [table[0] for table in tables]
        for name in table_names:
            print(f"- {name}")
        
        print("\n--- ESTRUTURA DAS TABELAS (COLUNAS) ---\n")

        # 2. Para cada tabela, mostra suas colunas e procura pelas palavras-chave
        for table_name in table_names:
            print(f"Estrutura da tabela '{table_name}':")
            cursor.execute(f"PRAGMA table_info('{table_name}');")
            columns = cursor.fetchall()
            for column in columns:
                col_id, col_name, col_type, _, _, _ = column
                print(f"  - Coluna: {col_name} (Tipo: {col_type})")
                
                # NOVO: Verifica se o nome da coluna contém alguma palavra-chave
                for keyword in KEYWORDS:
                    if keyword in col_name.lower():
                        found_columns.append((table_name, col_name))
                        # Se já encontrou uma keyword, não precisa checar as outras para esta mesma coluna
                        break 
            print("-" * 20)

        # NOVO: Exibe o resumo da busca no final
        print("\n--- RESUMO DA BUSCA POR COLUNA DE OPERADORA ---\n")
        if not found_columns:
            print("BUSCA CONCLUÍDA: Nenhuma coluna com nome suspeito de conter informação de operadora foi encontrada.")
        else:
            print("BUSCA CONCLUÍDA: Foram encontradas as seguintes colunas suspeitas:")
            for table, column in found_columns:
                print(f"  - Tabela: '{table}', Coluna: '{column}'")

except sqlite3.Error as e:
    print(f"Ocorreu um erro de banco de dados: {e}")
finally:
    if conn:
        conn.close()