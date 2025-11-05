# Use uma imagem base leve do Python.
FROM python:3.9-slim

# Define o diretório de trabalho dentro do container.
WORKDIR /app

# Copia o arquivo de requisitos (se você tiver um) para o diretório de trabalho.
COPY requirements.txt ./

# Instala as dependências.
RUN pip install --no-cache-dir -r requirements.txt

# Copia todo o contexto de build (código-fonte) para o diretório de trabalho no container.
COPY . .

# Adiciona o diretório de trabalho ao PYTHONPATH para que o Python encontre os módulos locais.
ENV PYTHONPATH /app

# Comando para iniciar o servidor Uvicorn.
# Ele irá servir a aplicação 'app' do arquivo 'main.py'.
# --host 0.0.0.0 permite que o servidor seja acessado de fora do container.
CMD ["uvicorn", "main:app", "--host", "0.0.0.0", "--port", "8000"]