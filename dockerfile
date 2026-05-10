# Usa uma imagem base Python leve
FROM python:3.10-slim-buster

# Define o diretório de trabalho dentro do contêiner
WORKDIR /app

# Copia o arquivo de requisitos e instala as dependências
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Copia o script Python para o contêiner
COPY script_duckdb.py .

# Comando para executar o script Python quando o contêiner iniciar
CMD ["python", "script_duckdb.py"]
