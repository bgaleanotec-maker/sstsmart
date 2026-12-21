"""Configuración de gunicorn para producción (Render).

Gunicorn lee este archivo solo cuando arranca desde la raíz del repo. Los
argumentos de la línea de comandos (por ejemplo `-w 2`) tienen prioridad, así
que el comando de inicio recomendado es `bash scripts/start.sh`, sin flags.
"""
import os

# Un solo proceso con hilos: cabe en 512 MB y evita duplicar el scheduler.
workers = int(os.getenv('WEB_CONCURRENCY', '1'))
worker_class = 'gthread'
threads = int(os.getenv('GUNICORN_THREADS', '4'))

# Render enruta por PORT
bind = f"0.0.0.0:{os.getenv('PORT', '10000')}"

# Subidas de PDF y video pueden tardar más de 60 s
timeout = int(os.getenv('GUNICORN_TIMEOUT', '120'))
graceful_timeout = 30
keepalive = 5

# Recicla el proceso de forma ordenada cada ~500 peticiones para que la
# memoria que crezca con el tiempo se libere antes de tumbar la instancia.
max_requests = int(os.getenv('GUNICORN_MAX_REQUESTS', '500'))
max_requests_jitter = 50

accesslog = '-'
errorlog = '-'
loglevel = os.getenv('GUNICORN_LOGLEVEL', 'info')
