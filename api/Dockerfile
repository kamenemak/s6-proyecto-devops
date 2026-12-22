# Imagen base liviana y con versión fija de Python
FROM python:3.12-slim
WORKDIR /app
# Las dependencias se copian primero para aprovechar la caché de capas
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt
COPY src/ ./src/
COPY tests/ ./tests/
ENV PYTHONPATH=/app/src
# Se ejecuta con un usuario sin privilegios
RUN useradd --system --no-create-home apiuser
USER apiuser
EXPOSE 5000
# --no-control-socket: el usuario sin privilegios no tiene carpeta personal donde crear el socket
CMD ["gunicorn", "--bind", "0.0.0.0:5000", "--no-control-socket", "--access-logfile", "-", "app:app"]
