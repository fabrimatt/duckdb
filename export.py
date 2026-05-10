# --- Exemplo 3: Exportar resultados ---
print("\n--- Exportando resultados ---")

# Exportar para Parquet local
output_parquet_path = 'saida.parquet'
duckdb.query(f"COPY (SELECT * FROM read_csv('clientes.csv')) TO '{output_parquet_path}' (FORMAT PARQUET)")
print(f"Dados de 'clientes.csv' exportados para '{output_parquet_path}'.")

# Verificar o conteúdo do arquivo Parquet exportado
exported_df = pd.read_parquet(output_parquet_path)
print(f"\nConteúdo do '{output_parquet_path}':")
print(exported_df)

# Exportar para CSV local (exemplo)
output_csv_path = 'saida_compras_filtradas.csv'
duckdb.query(f"COPY (SELECT produto, valor FROM read_parquet('compras.parquet') WHERE valor > 500) TO '{output_csv_path}' (HEADER, DELIMITER ',')")
print(f"\nCompras filtradas exportadas para '{output_csv_path}'.")

# --- Limpeza (opcional, para testes) ---
# os.remove('clientes.csv')
# os.remove('compras.parquet')
# os.remove('saida.parquet')
# os.remove('saida_compras_filtradas.csv')
