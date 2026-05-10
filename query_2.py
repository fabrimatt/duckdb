# --- Exemplo 2: Join múltiplas fontes ---
print("\n--- Join de múltiplas fontes (CSV e Parquet) ---")
join_result = duckdb.query("""
SELECT c.nome, c.email, v.produto, v.valor
FROM read_csv('clientes.csv') c
JOIN read_parquet('compras.parquet') v
ON c.id = v.cliente_id
WHERE v.valor > 100
ORDER BY c.nome, v.valor DESC
""").to_df()
print("Resultado do Join de 'clientes.csv' e 'compras.parquet':")
print(join_result)
