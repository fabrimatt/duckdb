import duckdb
import pandas as pd
import os

# --- Preparação de dados de exemplo ---
# Cria um arquivo CSV local para simular uma das fontes
if not os.path.exists('clientes.csv'):
    data_clientes = {
        'id': [1, 2, 3, 4, 5],
        'nome': ['Alice', 'Bob', 'Charlie', 'David', 'Eve'],
        'email': ['alice@email.com', 'bob@email.com', 'charlie@email.com', 'david@email.com', 'eve@email.com']
    }
    pd.DataFrame(data_clientes).to_csv('clientes.csv', index=False)
    print("Arquivo 'clientes.csv' criado.")

# Cria um arquivo Parquet local para simular outra fonte
if not os.path.exists('compras.parquet'):
    data_compras = {
        'cliente_id': [1, 2, 1, 3, 4, 2, 5, 3],
        'produto': ['Livro', 'Fone', 'Caneta', 'Teclado', 'Mouse', 'Monitor', 'Webcam', 'Mesa'],
        'valor': [150, 300, 20, 800, 120, 1200, 50, 400],
        'data': ['2025-01-10', '2025-01-12', '2025-01-15', '2025-02-01', '2025-02-05', '2025-02-10', '2025-03-01', '2025-03-05']
    }
    pd.DataFrame(data_compras).to_parquet('compras.parquet', index=False)
    print("Arquivo 'compras.parquet' criado.")

# --- Exemplo 1: SQL direto em CSV/Parquet (simulando S3 com arquivos locais) ---
print("\n--- SQL direto em arquivos locais (CSV/Parquet) ---")
# Para simular S3, o DuckDB pode ler diretamente de URLs S3 se configurado com credenciais
# Para este exemplo Docker, usaremos arquivos locais que o DuckDB pode ler diretamente.
# Se você quiser testar com S3 real, precisará configurar as credenciais AWS no ambiente Docker.

# Exemplo de leitura de um arquivo Parquet local
result_parquet = duckdb.query("""
SELECT produto, COUNT(*) as total_vendas
FROM 'compras.parquet'
WHERE valor > 100
GROUP BY 1
ORDER BY total_vendas DESC
""").to_df()
print("Resultado da query em 'compras.parquet':")
print(result_parquet)

# Exemplo de leitura de um arquivo CSV local
result_csv = duckdb.query("""
SELECT nome, email
FROM 'clientes.csv'
WHERE id = 1
""").to_df()
print("\nResultado da query em 'clientes.csv':")
print(result_csv)
