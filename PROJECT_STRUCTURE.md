# 📁 Structure du Projet

Vue d'ensemble complète de l'organisation du projet Comparateur Prix Tech TN.

---

## 🌳 Arborescence Complète

```
comparateur-prix-tn/
│
├── 📄 README.md                          # Documentation principale
├── 📄 QUICKSTART.md                      # Guide démarrage rapide
├── 📄 CAHIER_DES_CHARGES.md              # Spécifications complètes
├── 📄 ARCHITECTURE_TECHNIQUE.md          # Architecture détaillée
├── 📄 PROJECT_STRUCTURE.md               # Ce fichier
├── 📄 docker-compose.yml                 # Configuration Docker
├── 📄 .gitignore                         # Fichiers ignorés par Git
│
├── 🐍 backend-scraper/                   # SERVICE DE SCRAPING PYTHON
│   ├── 📄 README.md                      # Documentation scraper
│   ├── 📄 requirements.txt               # Dépendances Python
│   ├── 📄 Dockerfile                     # Image Docker
│   ├── 📄 .env.example                   # Template variables env
│   │
│   ├── 🕷️ scrapers/                      # Scrapers par site
│   │   ├── __init__.py                   # Registry des scrapers
│   │   ├── base_scraper.py               # Classe abstraite de base
│   │   ├── tunisianet_scraper.py         # Scraper Tunisianet ✅
│   │   ├── mytek_scraper.py              # Scraper MyTek ✅
│   │   ├── wikishop_scraper.py           # Scraper Wikishop 🔜
│   │   ├── megapc_scraper.py             # Scraper Mega PC 🔜
│   │   └── sbsinformatique_scraper.py    # Scraper SBS 🔜
│   │
│   ├── ⚙️ processors/                     # Traitement de données
│   │   ├── __init__.py
│   │   ├── product_matcher.py            # Déduplication produits ✅
│   │   ├── price_normalizer.py           # Normalisation prix 🔜
│   │   ├── image_downloader.py           # Download images 🔜
│   │   └── specs_parser.py               # Parse specs techniques 🔜
│   │
│   ├── ⏰ scheduler/                      # Tâches automatisées Celery
│   │   ├── __init__.py
│   │   ├── celery_app.py                 # Config Celery + Beat ✅
│   │   └── tasks.py                      # Tâches asynchrones ✅
│   │
│   ├── 💾 database/                       # Gestion base de données
│   │   ├── __init__.py
│   │   ├── models.py                     # Modèles SQLAlchemy 🔜
│   │   ├── connection.py                 # Pool de connexions 🔜
│   │   └── migrations/                   # Migrations SQL 🔜
│   │
│   ├── 🔌 api/                            # API FastAPI
│   │   ├── __init__.py
│   │   ├── main.py                       # Application FastAPI 🔜
│   │   ├── routes/                       # Routes API 🔜
│   │   └── schemas/                      # Schémas Pydantic 🔜
│   │
│   ├── ⚙️ config/                         # Configuration
│   │   ├── __init__.py
│   │   ├── settings.py                   # Settings Pydantic ✅
│   │   └── sites_config.json             # Config sites 🔜
│   │
│   ├── 🛠️ utils/                          # Utilitaires
│   │   ├── __init__.py
│   │   ├── logger.py                     # Configuration logging 🔜
│   │   └── helpers.py                    # Fonctions helper 🔜
│   │
│   ├── 🧪 tests/                          # Tests
│   │   ├── __init__.py
│   │   ├── test_scrapers.py              # Tests scrapers 🔜
│   │   ├── test_processors.py            # Tests processors 🔜
│   │   └── test_tasks.py                 # Tests Celery 🔜
│   │
│   ├── 📜 scripts/                        # Scripts utilitaires
│   │   ├── run_scraper.py                # Lancer scraping manuel ✅
│   │   ├── seed_database.py              # Peupler DB initiale 🔜
│   │   └── migrate.py                    # Migrations DB 🔜
│   │
│   └── 📊 logs/                           # Fichiers de logs
│       └── .gitkeep
│
├── ⚛️ frontend/                           # APPLICATION NEXT.JS
│   ├── 📄 README.md                      # Documentation frontend
│   ├── 📄 package.json                   # Dépendances Node
│   ├── 📄 next.config.js                 # Config Next.js
│   ├── 📄 tailwind.config.js             # Config TailwindCSS
│   ├── 📄 tsconfig.json                  # Config TypeScript
│   ├── 📄 Dockerfile.dev                 # Docker dev
│   ├── 📄 .env.example                   # Template variables
│   │
│   ├── 📱 app/                            # Next.js App Router
│   │   ├── layout.tsx                    # Layout principal 🔜
│   │   ├── page.tsx                      # Page d'accueil 🔜
│   │   ├── globals.css                   # Styles globaux 🔜
│   │   │
│   │   ├── (routes)/                     # Routes groupées
│   │   │   ├── smartphones/
│   │   │   │   ├── page.tsx              # Liste smartphones 🔜
│   │   │   │   └── [slug]/
│   │   │   │       └── page.tsx          # Détail produit 🔜
│   │   │   ├── ordinateurs-portables/
│   │   │   │   └── page.tsx              # Liste PC 🔜
│   │   │   ├── pc-gaming/
│   │   │   ├── marques/
│   │   │   │   └── [slug]/
│   │   │   │       └── page.tsx          # Page marque 🔜
│   │   │   ├── recherche/
│   │   │   │   └── page.tsx              # Page recherche 🔜
│   │   │   └── comparaison/
│   │   │       └── page.tsx              # Comparaison 🔜
│   │   │
│   │   └── api/                          # API Routes
│   │       ├── products/
│   │       │   ├── route.ts              # GET /api/products 🔜
│   │       │   ├── [id]/
│   │       │   │   └── route.ts          # GET /api/products/:id 🔜
│   │       │   └── search/
│   │       │       └── route.ts          # GET /api/products/search 🔜
│   │       ├── prices/
│   │       │   ├── history/
│   │       │   │   └── route.ts          # Historique prix 🔜
│   │       │   └── alerts/
│   │       │       └── route.ts          # Alertes prix 🔜
│   │       └── scraping/
│   │           └── webhook/
│   │               └── route.ts          # Webhook scraper 🔜
│   │
│   ├── 🧩 components/                     # Composants React
│   │   ├── ui/                           # Composants UI (shadcn)
│   │   │   ├── button.tsx
│   │   │   ├── card.tsx
│   │   │   ├── input.tsx
│   │   │   ├── select.tsx
│   │   │   └── ...                       # Autres composants UI 🔜
│   │   │
│   │   ├── product/                      # Composants produits
│   │   │   ├── ProductCard.tsx           # Carte produit 🔜
│   │   │   ├── ProductGrid.tsx           # Grille produits 🔜
│   │   │   ├── ProductDetail.tsx         # Détail produit 🔜
│   │   │   ├── PriceComparison.tsx       # Comparaison prix 🔜
│   │   │   └── PriceHistoryChart.tsx     # Graphique prix 🔜
│   │   │
│   │   ├── search/                       # Composants recherche
│   │   │   ├── SearchBar.tsx             # Barre recherche 🔜
│   │   │   ├── Filters.tsx               # Filtres 🔜
│   │   │   └── SortOptions.tsx           # Options de tri 🔜
│   │   │
│   │   └── layout/                       # Composants layout
│   │       ├── Header.tsx                # En-tête 🔜
│   │       ├── Footer.tsx                # Pied de page 🔜
│   │       ├── Breadcrumb.tsx            # Fil d'Ariane 🔜
│   │       └── Navigation.tsx            # Navigation 🔜
│   │
│   ├── 📚 lib/                            # Librairies et utils
│   │   ├── db.ts                         # Client Prisma 🔜
│   │   ├── utils.ts                      # Utilitaires 🔜
│   │   ├── seo.ts                        # Helpers SEO 🔜
│   │   ├── analytics.ts                  # Analytics 🔜
│   │   └── api-client.ts                 # Client API 🔜
│   │
│   ├── 💾 prisma/                         # Prisma ORM
│   │   └── schema.prisma                 # Schéma DB ✅ (voir ARCHITECTURE)
│   │
│   ├── 🎨 styles/                         # Styles
│   │   └── globals.css                   # CSS global 🔜
│   │
│   ├── 🌐 public/                         # Fichiers statiques
│   │   ├── images/                       # Images
│   │   ├── icons/                        # Icônes
│   │   ├── robots.txt                    # SEO robots 🔜
│   │   ├── sitemap.xml                   # Sitemap 🔜
│   │   └── manifest.json                 # PWA manifest 🔜
│   │
│   └── 🧪 __tests__/                      # Tests
│       └── ...                           # Tests unitaires 🔜
│
├── 📚 docs/                               # DOCUMENTATION
│   ├── CAHIER_DES_CHARGES.md             # Voir racine ✅
│   ├── ARCHITECTURE_TECHNIQUE.md         # Voir racine ✅
│   ├── API_DOCUMENTATION.md              # Doc API 🔜
│   ├── DEPLOYMENT_GUIDE.md               # Guide déploiement 🔜
│   ├── SEO_STRATEGY.md                   # Stratégie SEO 🔜
│   └── CONTRIBUTING.md                   # Guide contribution 🔜
│
└── 📜 scripts/                            # Scripts globaux
    ├── deploy.sh                         # Script déploiement 🔜
    ├── backup_db.sh                      # Backup DB 🔜
    └── setup_dev.sh                      # Setup dev env 🔜
```

---

## 📊 Légende

| Symbole | Signification |
|---------|---------------|
| ✅ | Implémenté |
| 🔜 | À implémenter |
| 🐍 | Python |
| ⚛️ | Next.js / React |
| 💾 | Base de données |
| 🕷️ | Web Scraping |
| ⚙️ | Configuration |
| 🧪 | Tests |
| 📄 | Documentation |

---

## 🗂️ Organisation par Fonctionnalité

### 1. Scraping (Backend Python)

```
backend-scraper/
├── scrapers/          → Collecte données sites
├── processors/        → Nettoyage et normalisation
└── scheduler/         → Automatisation (Celery)
```

**Flux:**
```
Site Web → Scraper → Processor → Database → API → Frontend
```

### 2. API & Base de Données

```
backend-scraper/api/   → FastAPI endpoints
frontend/prisma/       → Schéma DB + Client
```

**Requêtes:**
```
Frontend → Next.js API Route → Prisma → PostgreSQL
Frontend → FastAPI → SQLAlchemy → PostgreSQL
```

### 3. Interface Utilisateur

```
frontend/
├── app/              → Pages (Next.js App Router)
├── components/       → Composants réutilisables
└── lib/              → Logique métier
```

**Navigation:**
```
/ (homepage)
├── /smartphones
│   └── /smartphones/apple-iphone-15-pro
├── /ordinateurs-portables
├── /pc-gaming
└── /recherche
```

---

## 🔄 Flux de Données

### Scraping → Database

```mermaid
graph LR
    A[Sites E-commerce] --> B[Scrapers]
    B --> C[Product Matcher]
    C --> D[PostgreSQL]
    B --> E[Redis Cache]
    D --> F[Frontend API]
```

### Utilisateur → Recherche

```
User Input → SearchBar → API /api/products/search
         → PostgreSQL Full-Text Search → Results → ProductGrid
```

### Alertes Prix

```
Celery Beat (1h) → Check Price Alerts → Price Changed?
                → YES → Send Email → Mark Sent
                → NO  → Skip
```

---

## 📦 Packages Principaux

### Backend (Python)

| Package | Usage | Version |
|---------|-------|---------|
| `scrapy` | Framework scraping | 2.11.0 |
| `beautifulsoup4` | Parsing HTML | 4.12.3 |
| `celery` | Tâches asynchrones | 5.4.0 |
| `fastapi` | API REST | 0.111.0 |
| `sqlalchemy` | ORM | 2.0.31 |
| `redis` | Cache | 5.0.7 |

### Frontend (Node.js)

| Package | Usage | Version |
|---------|-------|---------|
| `next` | Framework React | 14.2.0 |
| `@prisma/client` | ORM | 5.18.0 |
| `react` | UI Library | 18.3.0 |
| `tailwindcss` | CSS Framework | 3.4.0 |
| `recharts` | Graphiques | 2.12.0 |
| `zod` | Validation | 3.23.0 |

---

## 🔐 Fichiers de Configuration

### Variables d'Environnement

```
/.env.example                    # Template principal
/backend-scraper/.env.example    # Template backend
/frontend/.env.example           # Template frontend
```

**IMPORTANT:** Ne jamais committer les fichiers `.env` !

### Configuration Docker

```
/docker-compose.yml              # Orchestration complète
/backend-scraper/Dockerfile      # Image Python
/frontend/Dockerfile.dev         # Image Next.js (dev)
```

---

## 🧪 Tests

### Structure des Tests

```
backend-scraper/tests/
├── test_scrapers.py           # Tests unitaires scrapers
├── test_processors.py         # Tests processors
└── test_tasks.py              # Tests Celery

frontend/__tests__/
├── components/                # Tests composants
├── pages/                     # Tests pages
└── lib/                       # Tests utilitaires
```

### Lancer les Tests

```bash
# Backend
cd backend-scraper
pytest

# Frontend
cd frontend
npm test
```

---

## 📈 Évolution Future

### Phase 1 (Actuelle)
- ✅ Scrapers de base
- ✅ Architecture complète
- 🔜 Frontend MVP
- 🔜 3 catégories produits

### Phase 2
- 🔜 5+ marchands
- 🔜 Alertes prix
- 🔜 Historique prix
- 🔜 Comptes utilisateurs

### Phase 3
- 🔜 Application mobile
- 🔜 API publique
- 🔜 Extension navigateur
- 🔜 Machine learning

---

## 🤝 Contribution

### Workflow Git

```bash
# Créer une branche
git checkout -b feature/nouvelle-fonctionnalite

# Développer et committer
git add .
git commit -m "feat: description"

# Pousser
git push origin feature/nouvelle-fonctionnalite

# Créer Pull Request sur GitHub
```

### Conventions de Nommage

**Branches:**
- `feature/` - Nouvelle fonctionnalité
- `fix/` - Correction bug
- `docs/` - Documentation
- `refactor/` - Refactoring
- `test/` - Tests

**Commits:**
- `feat:` - Nouvelle fonctionnalité
- `fix:` - Correction bug
- `docs:` - Documentation
- `style:` - Formatting
- `refactor:` - Refactoring
- `test:` - Tests
- `chore:` - Maintenance

---

**Dernière mise à jour:** 23 Novembre 2025
