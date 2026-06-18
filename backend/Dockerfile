# Image de base légère avec Python 3.12
FROM python:3.12-slim

WORKDIR /app

# iputils-ping : nécessaire pour que app/monitor.py puisse faire de vrais pings ICMP
RUN apt-get update \
    && apt-get install -y --no-install-recommends iputils-ping \
    && rm -rf /var/lib/apt/lists/*

# Dépendances Python (gunicorn en plus : serveur de production, pas le serveur de dev Flask)
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt gunicorn==22.0.0

# Code de l'application
COPY app/ ./app/
COPY run.py .

# Sécurité : on ne fait pas tourner l'app en root à l'intérieur du conteneur
RUN useradd --create-home appuser
USER appuser

EXPOSE 5000

# Docker peut surveiller la santé du conteneur via ce endpoint
HEALTHCHECK --interval=30s --timeout=5s --start-period=5s --retries=3 \
    CMD python -c "import urllib.request; urllib.request.urlopen('http://localhost:5000/api/health')" || exit 1

# Serveur de production (2 workers), pas le serveur de dev Flask
CMD ["gunicorn", "--bind", "0.0.0.0:5000", "--workers", "2", "run:app"]
