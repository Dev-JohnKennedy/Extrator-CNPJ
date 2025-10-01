# Extrator de Mailing de CNPJs da Receita Federal

## 🎯 Objetivo

Este projeto contém um script Python robusto para extrair, limpar e segmentar dados de empresas brasileiras a partir de um banco de dados massivo (`.sqlite` com mais de 20GB). A base de dados da Receita Federal, fonte primária destas informações, é **atualizada mensalmente**, tornando este script uma ferramenta reutilizável e estratégica para manter listas de prospecção (mailing) sempre atualizadas.

O objetivo final é gerar arquivos `.csv` segmentados por estado (UF), prontos para importação em sistemas de call center (como o 3C) ou para análise no Excel.

## ✨ Funcionalidades

- **Processamento de Big Data:** Capaz de manipular bancos de dados de dezenas de gigabytes sem esgotar a memória RAM, graças ao processamento em lotes (chunks).
- **Segmentação por Estado:** Gera automaticamente um conjunto de arquivos CSV, um para cada Unidade Federativa (UF) do Brasil.
- **Limpeza e Enriquecimento de Dados em Tempo Real:**
    - **Correção de CNPJ:** Formata automaticamente os CNPJs para garantir que todos tenham 14 dígitos, adicionando os "zeros à esquerda".
    - **Resolução de Municípios:** Converte códigos de municípios em nomes de cidades por extenso, utilizando `JOIN`.
- **Divisão Automática de Arquivos:** Saídas com mais de 1 milhão de linhas são divididas em partes (ex: `empresas_SP.csv`, `empresas_SP2.csv`), garantindo compatibilidade com o Microsoft Excel.
- **Interface Amigável:** Exibe uma barra de progresso (`tqdm`) no terminal, informando o status, a velocidade e o tempo estimado para conclusão.
- **Filtros Inteligentes:** Extrai apenas empresas com status "ATIVA" e com pelo menos um número de telefone cadastrado.

## 🛠️ Ferramentas do Projeto

### `main.py`
O script principal que executa todo o processo de ETL (Extração, Transformação e Carga).

### `inspector.py`
Um script utilitário para diagnosticar e explorar a estrutura do banco de dados. Como o esquema (nomes de tabelas e colunas) pode variar entre diferentes fontes do arquivo `.sqlite`, este script é essencial para:
- Listar todas as tabelas existentes.
- Mapear todas as colunas de cada tabela.
- Ajudar a corrigir rapidamente erros de "tabela não encontrada" ou "coluna não encontrada" ao adaptar as queries SQL em `main.py`.

**Como usar o inspetor:**
```bash
python inspector.py
```

## ⚙️ Instalação e Configuração

1. Clone ou faça o download deste repositório.
2. Coloque o arquivo de banco de dados `base_receita.sqlite` na mesma pasta dos scripts.
3. Crie um arquivo `requirements.txt` com o seguinte conteúdo:
   ```
   tqdm
   ```
4. Instale as dependências executando no terminal:
   ```bash
   pip install -r requirements.txt
   ```

## ▶️ Como Executar a Extração Principal

1. Navegue até a pasta do projeto pelo terminal.
2. Execute o script `main.py`:
   ```bash
   python main.py
   ```
3. Acompanhe o progresso no terminal. O processo pode levar várias horas.

## 📂 Saída

O script criará uma pasta `output/` com os arquivos `.csv` gerados, nomeados por estado e divididos em partes, se necessário.

---

**Aviso Legal:** A qualidade dos dados (especialmente telefones) é um reflexo do que está presente na fonte. O usuário deste script é responsável por garantir que o uso das informações extraídas esteja em conformidade com a Lei Geral de Proteção de Dados (LGPD).# Extrator-CNPJ
