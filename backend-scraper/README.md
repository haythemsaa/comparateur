# Backend Scraper - Comparateur Prix Tech TN

Service de scraping automatisé pour collecter les prix des produits tech depuis les sites e-commerce tunisiens.

## 🚀 Démarrage Rapide

### Prérequis

- Python 3.11+
- PostgreSQL 14+
- Redis 7+

### Installation

```bash
# 1. Créer environnement virtuel
python -m venv venv
source venv/bin/activate  # Linux/Mac
# ou
venv\Scripts\activate  # Windows

# 2. Installer dépendances
pip install -r requirements.txt

# 3. Installer Playwright browsers (pour scraping dynamique)
playwright install

# 4. Configuration
cp .env.example .env
# Éditer .env avec vos credentials
```

### Configuration

Créer un fichier `.env`:

```env
DATABASE_URL=postgresql://user:password@localhost:5432/comparateur_prix
REDIS_URL=redis://localhost:6379/0
DEBUG=True
```

## 📦 Structure

```
backend-scraper/
├── scrapers/           # Scrapers par site
│   ├── base_scraper.py
│   ├── tunisianet_scraper.py
│   └── mytek_scraper.py
├── processors/         # Traitement données
│   └── product_matcher.py
├── scheduler/          # Celery tasks
│   ├── celery_app.py
│   └── tasks.py
├── config/            # Configuration
│   └── settings.py
└── tests/             # Tests
```

## 🔧 Utilisation

### Mode Manuel (Test)

```python
from scrapers import TunisianetScraper

# Initialiser le scraper
scraper = TunisianetScraper()

# Scraper 10 produits (pour test)
products = scraper.scrape_all(limit=10)

# Afficher résultats
for product in products:
    print(f"{product.name}: {product.price} TND")
```

### Mode Automatisé (Celery)

```bash
# Terminal 1: Démarrer Redis
redis-server

# Terminal 2: Démarrer Celery Worker
celery -A scheduler.celery_app worker --loglevel=info

# Terminal 3: Démarrer Celery Beat (scheduler)
celery -A scheduler.celery_app beat --loglevel=info

# Terminal 4: (Optionnel) Flower - Interface web Celery
celery -A scheduler.celery_app flower
# Ouvrir http://localhost:5555
```

### Lancer un Scraping Manuellement

```bash
# Via Python
python -c "from scheduler.tasks import scrape_merchant; scrape_merchant.delay('tunisianet')"

# Ou via script
python scripts/run_scraper.py --merchant tunisianet --limit 50
```

## 📋 Tâches Planifiées

| Tâche | Fréquence | Description |
|-------|-----------|-------------|
| `scrape_all_merchants` | Quotidien (2h) | Scraping complet |
| `scrape_popular_products` | Toutes les 6h | Top produits |
| `scrape_promotions` | Toutes les 4h | Pages promos |
| `update_aggregated_prices` | Toutes les 1h | Calcul min/max/avg |
| `send_price_alerts` | Toutes les 1h | Notifications |

## 🛠️ Développement

### Ajouter un Nouveau Scraper

1. Créer `scrapers/nouveausite_scraper.py`:

```python
from .base_scraper import BaseScraper, ScrapedProduct

class NouveauSiteScraper(BaseScraper):
    def __init__(self):
        super().__init__(
            merchant_name="NouveauSite",
            base_url="https://nouveausite.tn",
        )

    def get_category_urls(self):
        return [f"{self.base_url}/category"]

    def scrape_category(self, category_url):
        # Implémenter logique
        pass

    def scrape_product(self, product_url):
        # Implémenter logique
        pass
```

2. Enregistrer dans `scrapers/__init__.py`:

```python
from .nouveausite_scraper import NouveauSiteScraper

AVAILABLE_SCRAPERS = {
    'tunisianet': TunisianetScraper,
    'mytek': MytekScraper,
    'nouveausite': NouveauSiteScraper,  # Ajouter ici
}
```

### Tests

```bash
# Lancer tous les tests
pytest

# Tester un scraper spécifique
pytest tests/test_tunisianet_scraper.py

# Avec couverture
pytest --cov=scrapers --cov-report=html
```

## 📊 Monitoring

### Logs

Les logs sont générés dans `logs/`:

```bash
# Voir logs en temps réel
tail -f logs/app.log

# Filtrer par niveau
grep "ERROR" logs/app.log
```

### Flower (Interface Celery)

```bash
celery -A scheduler.celery_app flower
```

Ouvrir http://localhost:5555 pour voir:
- Tâches en cours
- Historique
- Workers actifs
- Statistiques

## ⚙️ Configuration Avancée

### Rate Limiting

Modifier dans le scraper:

```python
scraper = TunisianetScraper()
scraper.rate_limit = 3.0  # 3 secondes entre requêtes
```

### Proxy

Si besoin d'utiliser un proxy:

```env
USE_PROXY=True
PROXY_URL=http://proxy:8080
```

### User Agents

Rotation automatique des User-Agents pour éviter détection.
Personnaliser dans `base_scraper.py`:

```python
self.user_agents = [
    'Votre user agent personnalisé',
    # ...
]
```

## 🐳 Docker

```bash
# Build
docker-compose build

# Démarrer tous les services
docker-compose up -d

# Voir logs
docker-compose logs -f scraper

# Arrêter
docker-compose down
```

## 🔒 Bonnes Pratiques

### Scraping Éthique

1. **Respecter robots.txt**
2. **Rate limiting** (2-3s entre requêtes minimum)
3. **User-Agent identifiable**
4. **Ne pas surcharger** les serveurs
5. **Scraper aux heures creuses** (2h-6h)

### Gestion Erreurs

- ✅ Retry automatique (3 tentatives)
- ✅ Exponential backoff
- ✅ Logging détaillé
- ✅ Alertes si échec répétés

## 📈 Performance

### Optimisations

- **Connexion persistante** (requests.Session)
- **Concurrent scraping** (Celery parallelization)
- **Caching** (Redis)
- **Lazy loading** des images

### Benchmarks

| Site | Produits/min | Temps moyen/page |
|------|--------------|------------------|
| Tunisianet | ~60 | 2.5s |
| MyTek | ~50 | 2.8s |

## 🚨 Troubleshooting

### Erreur: "No products found"

- Vérifier que le site est accessible
- Checker si structure HTML a changé
- Tester en mode debug:

```python
import logging
logging.basicConfig(level=logging.DEBUG)
```

### Erreur: "Rate limited (429)"

- Augmenter `rate_limit`
- Vérifier si IP bloquée
- Utiliser un proxy

### Erreur: Database connection

- Vérifier PostgreSQL est démarré
- Vérifier credentials dans `.env`
- Tester connexion: `psql $DATABASE_URL`

## 📚 Ressources

- [Scrapy Documentation](https://docs.scrapy.org/)
- [Celery Documentation](https://docs.celeryproject.org/)
- [BeautifulSoup Documentation](https://www.crummy.com/software/BeautifulSoup/bs4/doc/)

## 📄 Licence

Propriétaire - Usage interne uniquement

---

**Développé avec ❤️ pour le marché tunisien**
