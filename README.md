# 🛒 Comparateur Prix Tech Tunisie

**Comparateur de prix intelligent pour produits technologiques en Tunisie**

> Trouvez les meilleurs prix pour smartphones, PC, gaming et plus encore parmi tous les sites e-commerce tunisiens.

---

## 📋 Vue d'Ensemble

Ce projet est un **comparateur de prix complet** spécialisé dans les produits technologiques vendus en Tunisie. Il agrège les prix de multiples marchands tunisiens (Tunisianet, MyTek, Wikishop, etc.) et aide les consommateurs à trouver les meilleures offres.

### ✨ Fonctionnalités Principales

- 🔍 **Recherche avancée** avec filtres (prix, marque, specs)
- 📊 **Comparaison de prix** en temps réel
- 📈 **Historique des prix** et graphiques
- 🔔 **Alertes prix** par email/SMS
- 🤖 **Scraping automatisé** de 5+ sites tunisiens
- 📱 **Responsive** (mobile-first)
- 🚀 **SEO optimisé** pour le marché tunisien
- 💰 **Affiliation** intégrée

---

## 🏗️ Architecture

### Stack Technologique

```
Frontend:  Next.js 14 (App Router) + TypeScript + TailwindCSS
Backend:   FastAPI (Python) + Celery
Database:  PostgreSQL + Redis
Scraping:  Python (BeautifulSoup + Scrapy)
Hosting:   Vercel (frontend) + DigitalOcean (backend)
```

### Structure du Projet

```
comparateur-prix-tn/
│
├── frontend/                # Next.js Application
│   ├── app/                 # Pages et routes
│   ├── components/          # Composants React
│   ├── lib/                 # Utilitaires
│   └── prisma/              # Schéma base de données
│
├── backend-scraper/         # Service de Scraping
│   ├── scrapers/            # Scrapers par site
│   ├── processors/          # Traitement données
│   ├── scheduler/           # Tâches automatisées (Celery)
│   └── api/                 # API FastAPI
│
├── docs/                    # Documentation
│   ├── CAHIER_DES_CHARGES.md
│   ├── ARCHITECTURE_TECHNIQUE.md
│   └── API_DOCUMENTATION.md
│
└── scripts/                 # Scripts utilitaires
```

---

## 🚀 Démarrage Rapide

### Prérequis

- Node.js 18+
- Python 3.11+
- PostgreSQL 14+
- Redis 7+

### Installation Complète

```bash
# 1. Cloner le repo
git clone https://github.com/haythemsaa/comparateur.git
cd comparateur

# 2. Backend Scraper
cd backend-scraper
python -m venv venv
source venv/bin/activate
pip install -r requirements.txt
cp .env.example .env
# Éditer .env avec vos credentials

# 3. Frontend
cd ../frontend
npm install
cp .env.example .env.local
# Éditer .env.local

# 4. Base de données
# Créer la DB PostgreSQL
createdb comparateur_prix

# Migrer le schéma
npx prisma db push

# 5. Démarrer Redis
redis-server
```

### Lancer le Projet

```bash
# Terminal 1: Backend Scraping Service
cd backend-scraper
celery -A scheduler.celery_app worker --loglevel=info

# Terminal 2: Celery Beat (scheduler)
celery -A scheduler.celery_app beat --loglevel=info

# Terminal 3: Frontend Next.js
cd frontend
npm run dev
```

Ouvrir http://localhost:3000

---

## 📚 Documentation

### Documents Principaux

| Document | Description |
|----------|-------------|
| [**Cahier des Charges**](CAHIER_DES_CHARGES.md) | Spécifications complètes du projet |
| [**Architecture Technique**](ARCHITECTURE_TECHNIQUE.md) | Architecture détaillée et schémas DB |
| [**Backend Scraper README**](backend-scraper/README.md) | Guide du service de scraping |
| API Documentation | Documentation API (à venir) |

### Concepts Clés

#### 1. Web Scraping Automatisé

Le système scrape automatiquement les sites e-commerce tunisiens:

```python
# Exemple: Scraper Tunisianet
from scrapers import TunisianetScraper

scraper = TunisianetScraper()
products = scraper.scrape_all(limit=100)
```

**Sites supportés:**
- ✅ Tunisianet
- ✅ MyTek
- 🔜 Wikishop
- 🔜 Mega PC
- 🔜 SBS Informatique

#### 2. Matching de Produits

Le système identifie les produits identiques entre différents marchands:

```
iPhone 15 Pro 256GB (Tunisianet) ←→ iPhone 15 Pro 256Go (MyTek)
```

Algorithme:
1. Match par EAN (code barre) - 100% précis
2. Match par nom normalisé - très précis
3. Fuzzy matching - bon pour variations

#### 3. Tâches Planifiées

| Tâche | Fréquence | Description |
|-------|-----------|-------------|
| Scraping complet | 1x/jour (2h) | Tous les produits |
| Top produits | Toutes les 6h | Produits populaires |
| Promotions | Toutes les 4h | Pages promos |
| Alertes prix | Toutes les 1h | Notifications |

---

## 🎯 Catégories de Produits

### Phase 1 (MVP)
- 📱 Smartphones
- 💻 Ordinateurs Portables
- 🖥️ PC de Bureau

### Phase 2
- ⌚ Smartwatches
- 🎧 Audio (casques, écouteurs)
- 🎮 Gaming (consoles, accessoires)
- 📷 Photo & Caméras
- 📱 Tablettes

---

## 🔍 SEO - Stratégie

### Mots-clés Cibles (Tunisie)

```
Principaux:
- "prix [produit] tunisie"
- "[produit] tunisie prix"
- "acheter [produit] tunisie"

Longue traîne:
- "meilleur prix iphone 15 tunisie"
- "comparateur prix smartphone tunisie"
- "pc portable gamer pas cher tunisie"
```

### Structure URLs

```
✅ Optimisé:
/smartphones/apple-iphone-15-pro
/ordinateurs-portables/dell-xps-13
/marques/samsung
/guide/meilleur-smartphone-2024

❌ À éviter:
/product?id=12345
/p/abc123
```

### Pages SEO Stratégiques

1. **Pages Catégories** (optimisées par catégorie)
2. **Pages Marques** (une page par marque)
3. **Guides d'Achat** (contenu éditorial)
4. **Comparatifs** (iPhone vs Samsung, etc.)
5. **Blog Tech** (actualité tech Tunisie)

---

## 💰 Modèle de Monétisation

### Sources de Revenus

1. **Affiliation (70%)**
   - Commission par clic vers marchand
   - Programmes d'affiliation existants
   - Deals directs avec marchands tunisiens

2. **Publicité (20%)**
   - Google AdSense
   - Display ads
   - Sponsored listings

3. **Services Premium (10%)**
   - Marchands premium (meilleur placement)
   - API payante pour partenaires
   - White label pour revendeurs

---

## 📊 KPIs & Objectifs

### Objectifs An 1

| Métrique | Objectif |
|----------|----------|
| Visiteurs uniques/mois | 50,000 |
| Produits en DB | 10,000+ |
| Marchands partenaires | 8-10 |
| Ranking Google | Top 3 pour mots-clés principaux |
| Taux de conversion | 2-3% |

### Métriques à Suivre

- **Trafic**: Visiteurs, pages vues, taux de rebond
- **Engagement**: Recherches, comparaisons, alertes créées
- **Business**: CTR affiliation, revenus/visiteur, coût acquisition
- **Technique**: Uptime, temps réponse, fraîcheur données

---

## ⚖️ Aspects Légaux

### Web Scraping en Tunisie

⚠️ **Important:**

1. **Légalité**: Zone grise en Tunisie - pas de législation spécifique
2. **Bonnes pratiques**:
   - Respecter robots.txt
   - Rate limiting (2s minimum entre requêtes)
   - User-Agent identifiable
   - Ne pas scraper données personnelles
   - Privilégier partenariats officiels

3. **Protection**:
   - Mentions légales complètes
   - Disclaimer: "Prix indicatifs, vérifier sur site marchand"
   - Politique de confidentialité (RGPD-like)

---

## 🛠️ Développement

### Ajouter un Nouveau Marchand

1. Créer le scraper:

```python
# backend-scraper/scrapers/nouveausite_scraper.py
from .base_scraper import BaseScraper, ScrapedProduct

class NouveauSiteScraper(BaseScraper):
    def __init__(self):
        super().__init__(
            merchant_name="NouveauSite",
            base_url="https://nouveausite.tn"
        )

    def get_category_urls(self):
        # Retourner URLs des catégories
        pass

    def scrape_category(self, url):
        # Scraper une catégorie
        pass

    def scrape_product(self, url):
        # Scraper un produit
        pass
```

2. Enregistrer dans `scrapers/__init__.py`

3. Tester:

```bash
python scripts/run_scraper.py --merchant nouveausite --limit 10
```

### Tests

```bash
# Backend
cd backend-scraper
pytest

# Frontend
cd frontend
npm test
```

---

## 🐳 Déploiement Docker

```bash
# Build et démarrer tous les services
docker-compose up -d

# Voir les logs
docker-compose logs -f

# Arrêter
docker-compose down
```

Services inclus:
- PostgreSQL
- Redis
- Backend Scraper
- Celery Worker
- Celery Beat

---

## 📈 Roadmap

### Phase 1: MVP (Mois 1-2)
- [x] Cahier des charges
- [x] Architecture technique
- [x] Scrapers de base (Tunisianet, MyTek)
- [ ] Frontend Next.js
- [ ] Base de données
- [ ] Scraping automatisé
- [ ] Pages produits
- [ ] Recherche et filtres

### Phase 2: Growth (Mois 3-6)
- [ ] 5+ marchands supplémentaires
- [ ] Alertes prix
- [ ] Historique prix (graphiques)
- [ ] Comptes utilisateurs
- [ ] Programme d'affiliation
- [ ] SEO contenu (guides, blog)

### Phase 3: Scale (Mois 6-12)
- [ ] Application mobile (PWA)
- [ ] Extension navigateur
- [ ] API publique
- [ ] Machine learning (recommandations)
- [ ] Expansion catégories (électroménager, mode)

---

## 🤝 Contribution

Pour le moment, projet privé. Contributions internes uniquement.

---

## 📞 Support

Pour toute question:
- Email: contact@votresite.tn
- Documentation: `/docs`

---

## 📄 Licence

Propriétaire - Tous droits réservés

---

## 🌟 Avantages Compétitifs

### Pourquoi ce Projet ?

1. **Local-first**: 100% focalisé sur le marché tunisien
2. **Pas de conversion**: Prix en TND (pas USD/EUR)
3. **Stock réel**: Disponibilité locale en Tunisie
4. **Langue**: Français (Arabe en Phase 2)
5. **Support**: Service client local
6. **Partenariats**: Relations directes avec marchands tunisiens

### vs Concurrence Internationale

| Critère | Notre Site | Google Shopping | Idealo |
|---------|-----------|-----------------|--------|
| Focus Tunisie | ✅ 100% | ❌ Minimal | ❌ Non |
| Prix TND | ✅ Natif | ❌ Conversion | ❌ Conversion |
| Stock local | ✅ Temps réel | ❌ Approximatif | ❌ Non |
| Sites TN | ✅ Tous | ⚠️ Partiels | ❌ Aucun |

---

## 🎓 Ressources & Technologies

### Documentation

- [Next.js Docs](https://nextjs.org/docs)
- [Prisma Docs](https://www.prisma.io/docs)
- [Celery Docs](https://docs.celeryproject.org/)
- [Scrapy Tutorial](https://docs.scrapy.org/)

### Outils

- **Design**: Figma
- **Analytics**: Google Analytics 4, Plausible
- **SEO**: Google Search Console, Ahrefs
- **Monitoring**: Sentry, UptimeRobot
- **CI/CD**: GitHub Actions

---

**Développé avec ❤️ pour le marché tech tunisien**

🇹🇳 **Made in Tunisia**
