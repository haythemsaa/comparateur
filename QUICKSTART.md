# ⚡ Guide de Démarrage Rapide

**Lancer le projet en 10 minutes**

---

## 🎯 Objectif

Ce guide vous permet de lancer rapidement le comparateur de prix en mode développement pour tester le scraping et voir les premiers résultats.

---

## 📋 Prérequis

Avant de commencer, vérifiez que vous avez:

- ✅ Python 3.11 ou supérieur
- ✅ Node.js 18 ou supérieur
- ✅ PostgreSQL 14 ou supérieur
- ✅ Redis

### Installation des Prérequis

#### macOS (avec Homebrew)

```bash
brew install python@3.11 node postgresql redis
```

#### Ubuntu/Debian

```bash
sudo apt update
sudo apt install python3.11 python3-pip nodejs npm postgresql redis-server
```

#### Windows

- Python: https://www.python.org/downloads/
- Node.js: https://nodejs.org/
- PostgreSQL: https://www.postgresql.org/download/windows/
- Redis: https://github.com/microsoftarchive/redis/releases

---

## 🚀 Étape 1: Setup Backend Scraper (5 min)

```bash
# 1. Aller dans le dossier backend
cd backend-scraper

# 2. Créer environnement virtuel Python
python3 -m venv venv

# 3. Activer l'environnement
# Sur macOS/Linux:
source venv/bin/activate
# Sur Windows:
venv\Scripts\activate

# 4. Installer les dépendances
pip install -r requirements.txt

# 5. Créer le fichier .env
cp .env.example .env

# 6. (Optionnel) Installer browsers Playwright
playwright install
```

---

## 🧪 Étape 2: Tester le Scraping (2 min)

### Test Simple (Sans Base de Données)

```bash
# Scraper 10 produits depuis Tunisianet
python scripts/run_scraper.py --merchant tunisianet --limit 10 --verbose
```

**Résultat attendu:**

```
Scraping de tunisianet...
✅ tunisianet: 10 produits scrapés

Exemples de produits scrapés:

1. Apple iPhone 15 Pro Max 256GB
   Prix: 4299.0 TND
   Marchand: Tunisianet
   URL: https://www.tunisianet.com.tn/...

2. Samsung Galaxy S24 Ultra 256GB
   Prix: 3899.0 TND
   ...
```

### Sauvegarder les Résultats en JSON

```bash
python scripts/run_scraper.py \
  --merchant tunisianet \
  --limit 50 \
  --output results/tunisianet.json
```

### Scraper Plusieurs Sites

```bash
# Scraper Tunisianet ET MyTek
python scripts/run_scraper.py --all --limit 20
```

---

## 💾 Étape 3: Setup Base de Données (3 min)

### Créer la Base de Données PostgreSQL

```bash
# 1. Démarrer PostgreSQL
# macOS (Homebrew):
brew services start postgresql

# Ubuntu/Debian:
sudo systemctl start postgresql

# 2. Créer la base de données
createdb comparateur_prix

# Ou via psql:
psql postgres
CREATE DATABASE comparateur_prix;
\q
```

### Configurer la Connexion

Éditer `backend-scraper/.env`:

```env
DATABASE_URL=postgresql://VOTRE_USER:VOTRE_PASSWORD@localhost:5432/comparateur_prix
```

Remplacer `VOTRE_USER` et `VOTRE_PASSWORD` par vos credentials PostgreSQL.

### Créer le Schéma

```bash
cd ..  # Retourner à la racine
cd frontend

# Installer Prisma (si pas encore fait)
npm install

# Créer les tables
npx prisma db push
```

---

## 🔄 Étape 4: Lancer Celery (Scraping Automatisé)

### Démarrer Redis

```bash
# macOS (Homebrew):
brew services start redis

# Ubuntu/Debian:
sudo systemctl start redis

# Ou manuellement:
redis-server
```

### Lancer Celery Worker

```bash
# Terminal 1: Worker
cd backend-scraper
source venv/bin/activate  # Activer l'env virtuel
celery -A scheduler.celery_app worker --loglevel=info
```

### Lancer Celery Beat (Scheduler)

```bash
# Terminal 2: Beat
cd backend-scraper
source venv/bin/activate
celery -A scheduler.celery_app beat --loglevel=info
```

### (Optionnel) Interface Web Flower

```bash
# Terminal 3: Flower
cd backend-scraper
source venv/bin/activate
celery -A scheduler.celery_app flower
```

Ouvrir http://localhost:5555

---

## 🌐 Étape 5: Lancer le Frontend (2 min)

```bash
# 1. Aller dans frontend
cd frontend

# 2. Installer dépendances
npm install

# 3. Copier .env
cp .env.example .env.local

# 4. Éditer .env.local avec vos variables

# 5. Lancer Next.js en dev
npm run dev
```

Ouvrir http://localhost:3000

---

## ✅ Vérifications

### 1. Le Scraping Fonctionne ?

```bash
cd backend-scraper
python scripts/run_scraper.py --merchant tunisianet --limit 5
```

✅ Doit afficher 5 produits

### 2. Redis Fonctionne ?

```bash
redis-cli ping
```

✅ Doit répondre: `PONG`

### 3. PostgreSQL Fonctionne ?

```bash
psql comparateur_prix -c "SELECT version();"
```

✅ Doit afficher la version de PostgreSQL

### 4. Celery Fonctionne ?

Dans un autre terminal:

```bash
cd backend-scraper
source venv/bin/activate
python -c "from scheduler.tasks import test_task; result = test_task.delay('Hello'); print(result.get())"
```

✅ Doit afficher: `{'status': 'success', 'message': 'Hello', ...}`

---

## 🎨 Interface Web

Une fois le frontend lancé (http://localhost:3000), vous devriez voir:

```
┌─────────────────────────────────────────┐
│  🔍 Rechercher un produit...            │
└─────────────────────────────────────────┘

📱 Smartphones    💻 PC Portables    🎮 Gaming

┌─────────────────────────────────────────┐
│  🔥 MEILLEURES OFFRES DU JOUR           │
│                                         │
│  [Produit 1]    [Produit 2]   [...]    │
└─────────────────────────────────────────┘
```

---

## 🐛 Problèmes Courants

### Erreur: "No module named 'scrapers'"

**Solution:**

```bash
cd backend-scraper
export PYTHONPATH="${PYTHONPATH}:$(pwd)"
```

### Erreur: "Connection refused" (Redis)

**Solution:** Démarrer Redis

```bash
redis-server
# ou
brew services start redis
```

### Erreur: "Connection refused" (PostgreSQL)

**Solution:** Démarrer PostgreSQL

```bash
# macOS:
brew services start postgresql

# Ubuntu/Debian:
sudo systemctl start postgresql
```

### Erreur: "Rate limited (429)"

**Solution:** Le site bloque temporairement. Augmenter `rate_limit` dans le scraper:

```python
scraper = TunisianetScraper()
scraper.rate_limit = 5.0  # 5 secondes au lieu de 2
```

---

## 📊 Prochaines Étapes

### 1. Explorer les Scrapers

```bash
# Voir les scrapers disponibles
cd backend-scraper
python -c "from scrapers import list_scrapers; print(list_scrapers())"
```

### 2. Tester le Matching de Produits

```python
from processors.product_matcher import ProductMatcher

matcher = ProductMatcher()

name1 = "iPhone 15 Pro Max 256GB"
name2 = "Apple iPhone 15 Pro Max 256Go"

same, score = matcher.are_same_product(name1, name2)
print(f"Same product? {same} (score: {score}%)")
```

### 3. Planifier un Scraping

```python
from scheduler.tasks import scrape_merchant

# Lancer un scraping asynchrone
result = scrape_merchant.delay('tunisianet', limit=100)

# Attendre résultat
print(result.get(timeout=300))
```

### 4. Consulter les Logs

```bash
# Logs du scraper
tail -f backend-scraper/logs/app.log

# Logs Celery
# Affichés dans le terminal du worker
```

---

## 🎓 Ressources Utiles

### Documentation

- [Cahier des Charges Complet](CAHIER_DES_CHARGES.md)
- [Architecture Technique](ARCHITECTURE_TECHNIQUE.md)
- [README Backend Scraper](backend-scraper/README.md)

### Commandes Utiles

```bash
# Lister les produits en DB
psql comparateur_prix -c "SELECT COUNT(*) FROM products;"

# Voir les tâches Celery
celery -A scheduler.celery_app inspect active

# Vider le cache Redis
redis-cli FLUSHALL

# Voir les logs Prisma
cd frontend
npx prisma studio  # Interface graphique DB
```

---

## ✨ Félicitations !

Vous avez maintenant un comparateur de prix fonctionnel en local ! 🎉

**Prochaines étapes recommandées:**

1. ✅ Tester le scraping de différents sites
2. ✅ Personnaliser le frontend
3. ✅ Ajouter plus de marchands
4. ✅ Implémenter les fonctionnalités manquantes
5. ✅ Déployer en production

---

**Besoin d'aide ?**

- 📖 Lire la documentation complète: [README.md](README.md)
- 🐛 Signaler un bug: Créer une issue GitHub
- 💬 Questions: contact@votresite.tn

---

**Bon développement ! 🚀**
