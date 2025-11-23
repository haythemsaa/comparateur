"""
Celery App - Gestion des tâches asynchrones de scraping

Configuration:
- Broker: Redis
- Backend: Redis
- Tâches planifiées avec Celery Beat
"""

from celery import Celery
from celery.schedules import crontab
import os
from dotenv import load_dotenv

load_dotenv()

# Configuration Redis
REDIS_URL = os.getenv('REDIS_URL', 'redis://localhost:6379/0')

# Initialiser Celery
app = Celery(
    'comparateur_scraper',
    broker=REDIS_URL,
    backend=REDIS_URL,
    include=['scheduler.tasks']
)

# Configuration
app.conf.update(
    # Timezone
    timezone='Africa/Tunis',
    enable_utc=True,

    # Résultats
    result_expires=3600,  # 1 heure
    result_backend_transport_options={'master_name': 'mymaster'},

    # Tasks
    task_serializer='json',
    accept_content=['json'],
    result_serializer='json',

    # Worker
    worker_prefetch_multiplier=1,
    worker_max_tasks_per_child=50,

    # Retry
    task_acks_late=True,
    task_reject_on_worker_lost=True,
)

# ===== PLANIFICATION DES TÂCHES =====
app.conf.beat_schedule = {
    # Scraping complet - 1 fois par jour à 2h du matin
    'scrape-all-merchants-daily': {
        'task': 'scheduler.tasks.scrape_all_merchants',
        'schedule': crontab(hour=2, minute=0),
        'options': {'queue': 'scraping'}
    },

    # Scraping prioritaire (produits populaires) - toutes les 6h
    'scrape-popular-products': {
        'task': 'scheduler.tasks.scrape_popular_products',
        'schedule': crontab(hour='*/6'),
        'options': {'queue': 'scraping'}
    },

    # Scraping promotions - toutes les 4h
    'scrape-promotions': {
        'task': 'scheduler.tasks.scrape_promotions',
        'schedule': crontab(hour='*/4'),
        'options': {'queue': 'scraping'}
    },

    # Nettoyage des logs - 1 fois par semaine
    'cleanup-old-logs': {
        'task': 'scheduler.tasks.cleanup_old_logs',
        'schedule': crontab(day_of_week=0, hour=3, minute=0),
        'options': {'queue': 'maintenance'}
    },

    # Mise à jour des prix agrégés - toutes les heures
    'update-aggregated-prices': {
        'task': 'scheduler.tasks.update_aggregated_prices',
        'schedule': crontab(minute=0),
        'options': {'queue': 'processing'}
    },

    # Envoi des alertes prix - toutes les heures
    'send-price-alerts': {
        'task': 'scheduler.tasks.send_price_alerts',
        'schedule': crontab(minute=30),
        'options': {'queue': 'notifications'}
    },
}

# Routing des queues
app.conf.task_routes = {
    'scheduler.tasks.scrape_*': {'queue': 'scraping'},
    'scheduler.tasks.send_*': {'queue': 'notifications'},
    'scheduler.tasks.update_*': {'queue': 'processing'},
    'scheduler.tasks.cleanup_*': {'queue': 'maintenance'},
}

if __name__ == '__main__':
    app.start()
