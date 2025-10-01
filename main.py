import sqlite3
import csv
import os
import time
from tqdm import tqdm

# --- CONFIGURAÇÕES ---
DB_FILE = 'base_receita.sqlite'
OUTPUT_DIR = 'output'
CHUNK_SIZE = 50000

# Lista de Unidades Federativas do Brasil
ESTADOS_UF = [
    'AL', 'BA', 'CE', 'MA', 'PB', 
    'PE', 'PI', 'RN', 'SE'
]

# --- FUNÇÃO PRINCIPAL DE PROCESSAMENTO ---

def extrair_dados_por_estado(uf, conn):
    """
    Extrai os dados de um estado específico e salva em um arquivo CSV, mostrando o progresso.
    """
    output_filename = os.path.join(OUTPUT_DIR, f'empresas_{uf}.csv')
    print(f"--- Preparando extração para o estado: {uf} ---")

    count_cursor = conn.cursor()
    # A QUERY de contagem e JOIN para juntar
    count_query = """
    SELECT COUNT(*)
    FROM ESTABELE c
    JOIN EMPRESA e ON c.CNPJ_BASICO = e.CNPJ_BASICO
    JOIN MUNICIPIO m ON c.MUNICIPIO = m.CD_MUNICIPIO
    WHERE c.UF = ? AND c.CD_SIT_CADASTRO = 2 AND (c.TEL_1 IS NOT NULL AND c.TEL_1 <> '')
    """
    count_cursor.execute(count_query, (uf,))
    total_rows = count_cursor.fetchone()[0]
    count_cursor.close()

    if total_rows == 0:
        print(f"Nenhuma empresa ativa com telefone encontrada para {uf}. Pulando.\n")
        return

    print(f"Encontradas {total_rows} empresas. Exportando para: {output_filename}")

    # A query principal
    query = """
    SELECT
        e.RAZAO_SOCIAL,
        c.NM_FANTASIA,
        PRINTF('%08d', c.CNPJ_BASICO) || PRINTF('%04d', c.CNPJ_ORDEM) || PRINTF('%02d', c.CNPJ_DV) AS cnpj_completo,
        c.LOGRADOURO,
        c.NUMERO,
        m.MUNICIPIO AS nome_municipio, -- SUBSTITUIU BAIRRO E O CÓDIGO DO MUNICÍPIO
        c.UF,
        c.CEP,
        c.DDD_1 || c.TEL_1 AS telefone_1,
        c.DDD_2 || c.TEL_2 AS telefone_2,
        c.EMAIL
    FROM
        ESTABELE c
    JOIN
        EMPRESA e ON c.CNPJ_BASICO = e.CNPJ_BASICO
    JOIN -- NOVO JOIN para buscar o nome do município
        MUNICIPIO m ON c.MUNICIPIO = m.CD_MUNICIPIO
    WHERE
        c.UF = ? AND
        c.CD_SIT_CADASTRO = 2 AND
        (c.TEL_1 IS NOT NULL AND c.TEL_1 <> '')
    """

    cursor = conn.cursor()
    cursor.execute(query, (uf,))

    # O cabeçalho do CSV
    headers = [
        'razao_social', 'nome_fantasia', 'cnpj', 'logradouro', 'numero',
        'municipio', 'uf', 'cep', 'telefone_1', 'telefone_2', 'email'
    ]

    try:
        with open(output_filename, 'w', newline='', encoding='utf-8') as csvfile:
            writer = csv.writer(csvfile)
            writer.writerow(headers)

            with tqdm(total=total_rows, unit=" empresas", desc=f"Exportando {uf}") as pbar:
                while True:
                    rows = cursor.fetchmany(CHUNK_SIZE)
                    if not rows:
                        break
                    
                    writer.writerows(rows)
                    pbar.update(len(rows))

    except Exception as e:
        print(f"\nOcorreu um erro ao processar o estado {uf}: {e}")
        return
    finally:
        cursor.close()

    print(f"--- Finalizada a extração para {uf}. ---\n")


# --- SCRIPT PRINCIPAL ---

if __name__ == '__main__':
    start_time = time.time()

    if not os.path.exists(DB_FILE):
        print(f"Erro: Arquivo do banco de dados '{DB_FILE}' não encontrado.")
        exit()

    if not os.path.exists(OUTPUT_DIR):
        os.makedirs(OUTPUT_DIR)
        print(f"Diretório '{OUTPUT_DIR}' criado.")

    try:
        print(f"Conectando ao banco de dados '{DB_FILE}'...")
        conn = sqlite3.connect(DB_FILE)

        for estado in ESTADOS_UF:
            extrair_dados_por_estado(estado, conn)

    except sqlite3.Error as e:
        print(f"Erro de banco de dados: {e}")
    finally:
        if conn:
            conn.close()
            print("Conexão com o banco de dados fechada.")

    end_time = time.time()
    total_time = end_time - start_time
    print(f"Processo completo! Tempo total de execução: {total_time/60:.2f} minutos.")