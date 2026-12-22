"""
Configuration gunicorn de production :  gunicorn -c deploy/gunicorn.conf.py config.wsgi

gunicorn n'écoute que sur la boucle locale : c'est le proxy inverse (nginx, voir nginx.conf.example) qui est exposé
et qui gère HTTPS. Variables d'environnement lues par Django : voir .env.example.
"""

import multiprocessing

bind = "127.0.0.1:8000"

# Quelques processus, plusieurs fils chacun : la conversion des cours (CPU) et les requêtes se chevauchent.
# La base SQLite (mode WAL) supporte ces accès concurrents ; au-delà de 4 processus, passez plutôt à PostgreSQL.
workers = min(4, multiprocessing.cpu_count() * 2 + 1)
threads = 2
worker_class = "gthread"

# La conversion à froid du plus gros cours dure quelques secondes (commande warm_courses au déploiement).
timeout = 60
graceful_timeout = 30

# Recycle les processus de temps en temps (fuites mémoire éventuelles des bibliothèques), sans à-coup simultané.
max_requests = 1000
max_requests_jitter = 100

# Journaux sur la sortie standard / d'erreur, collectés par systemd (journalctl) ou Docker.
# Les erreurs 500 de Django y apparaissent avec leur trace (voir LOGGING dans config/settings.py).
accesslog = "-"
errorlog = "-"
