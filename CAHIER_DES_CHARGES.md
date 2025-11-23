# Cahier des Charges - Comparateur de Prix Produits Tech Tunisie

## 📋 Table des Matières
1. [Contexte et Objectifs](#contexte-et-objectifs)
2. [Analyse du Marché Tunisien](#analyse-du-marché-tunisien)
3. [Fonctionnalités](#fonctionnalités)
4. [Architecture Technique](#architecture-technique)
5. [Stratégie de Collecte de Données](#stratégie-de-collecte-de-données)
6. [Optimisation SEO](#optimisation-seo)
7. [Design et UX](#design-et-ux)
8. [Planning et Phases](#planning-et-phases)
9. [Aspects Légaux](#aspects-légaux)

---

## 🎯 Contexte et Objectifs

### Vision
Créer le premier comparateur de prix complet pour les produits technologiques en Tunisie, permettant aux consommateurs de trouver les meilleurs prix et aux e-commerçants d'augmenter leur visibilité.

### Objectifs Principaux
- **Utilisateurs**: Économiser du temps et de l'argent en comparant les prix en un seul endroit
- **Business**: Générer du trafic qualifié et des commissions d'affiliation
- **SEO**: Devenir la référence en Tunisie pour "prix téléphone tunisie", "acheter PC tunisie", etc.

---

## 📊 Analyse du Marché Tunisien

### Principaux Sites E-commerce Tech en Tunisie

#### Sites Majeurs à Intégrer
1. **Tunisianet** (tunisianet.com.tn)
   - Leader du marché
   - Large catalogue (PC, téléphones, composants)

2. **MyTek** (mytek.tn)
   - Spécialisé high-tech
   - Bon stock de smartphones et PC

3. **Wikishop** (wikishop.tn)
   - Électronique et informatique

4. **Mega PC** (mega-pc.net)
   - Spécialiste PC et composants

5. **SBS Informatique** (sbsinformatique.com)
   - Boutique informatique établie

6. **Zoom** (zoom.com.tn)
   - Produits électroniques variés

7. **Electroplanet** (electroplanet.tn)
   - Chaîne nationale

8. **Carrefour Tunisie** (carrefour.tn)
   - Section tech

### Catégories de Produits Prioritaires
- 📱 **Smartphones** (Android, iPhone)
- 💻 **Ordinateurs Portables**
- 🖥️ **PC de Bureau et Composants**
- ⌚ **Smartwatches et Wearables**
- 🎧 **Audio (écouteurs, casques)**
- 📷 **Appareils Photo et Caméras**
- 🎮 **Gaming (consoles, accessoires)**
- 📱 **Tablettes**

---

## 🎨 Fonctionnalités

### 🔍 Fonctionnalités Principales (MVP)

#### 1. Recherche et Comparaison
- **Recherche par nom de produit**
- **Filtres avancés**:
  - Prix (min-max)
  - Marque
  - Catégorie
  - Disponibilité
  - Note/avis
- **Tri**: Prix croissant/décroissant, popularité, nouveauté
- **Comparaison côte à côte** (jusqu'à 4 produits)

#### 2. Pages Produits
- **Détails complets**:
  - Photos du produit
  - Description technique
  - Spécifications
  - Historique des prix (graphique)
  - Liste des marchands avec prix
  - Dernière mise à jour du prix
- **Alertes prix**: Notification email/SMS quand prix baisse

#### 3. Catégories et Navigation
- **Pages catégories** optimisées SEO
- **Fil d'Ariane** (breadcrumb)
- **Navigation facettée**
- **Top produits** par catégorie
- **Meilleures offres** du moment

#### 4. Fonctionnalités Utilisateur
- **Favoris/Wishlist** (avec/sans compte)
- **Historique des recherches**
- **Comparaisons sauvegardées**
- **Compte utilisateur** (optionnel pour MVP)

### 🚀 Fonctionnalités Avancées (Phase 2)

#### 5. Intelligence et Recommandations
- **Recommandations personnalisées**
- **Produits similaires**
- **"Souvent acheté avec"**
- **Score qualité/prix**

#### 6. Contenu et Engagement
- **Blog/Guide d'achat**
- **Tests et reviews**
- **Comparatifs éditoriaux**
- **Newsletter** avec les meilleures offres

#### 7. Mobile et Notifications
- **Application mobile** (PWA puis native)
- **Notifications push** pour alertes prix
- **Scan de code-barre** pour comparaison en magasin

#### 8. Outils Avancés
- **API publique** pour partenaires
- **Extension navigateur** pour alertes
- **Programme d'affiliation**

---

## 🏗️ Architecture Technique

### Stack Recommandé (Moderne et SEO-Optimisé)

#### Frontend
**Next.js 14+ (App Router)**
- **Pourquoi**:
  - SSR/SSG excellent pour SEO
  - Performance native
  - Image optimization
  - API routes intégrées
- **Framework CSS**: TailwindCSS
- **UI Components**: shadcn/ui ou NextUI
- **State Management**: Zustand ou React Context
- **Forms**: React Hook Form + Zod

#### Backend
**Option 1: Next.js Full-Stack (Recommandé pour MVP)**
- API Routes Next.js
- Serverless functions (Vercel/Netlify)

**Option 2: Backend Séparé (Scalabilité)**
- **Node.js + Express** ou **NestJS**
- **Python + FastAPI** (pour scraping avancé)

#### Base de Données
**PostgreSQL** (relationnel)
- Tables: products, prices, merchants, categories, users
- **ORM**: Prisma (Node.js) ou SQLAlchemy (Python)

**Redis** (cache)
- Cache des prix
- Sessions utilisateur
- Rate limiting

**Elasticsearch** (optionnel - recherche avancée)
- Recherche full-text performante
- Filtres facettés rapides

#### Web Scraping
**Architecture Microservice**

```
scraping-service/
├── scrapers/
│   ├── tunisianet_scraper.py
│   ├── mytek_scraper.py
│   ├── wikishop_scraper.py
│   └── base_scraper.py
├── scheduler/
│   └── cron_jobs.py
├── processors/
│   ├── price_normalizer.py
│   ├── product_matcher.py
│   └── image_processor.py
└── config/
    └── sites_config.json
```

**Technologies**:
- **Python** (langage principal)
- **Scrapy** ou **BeautifulSoup4 + Requests**
- **Playwright/Selenium** (pour sites dynamiques)
- **Celery** (tâches asynchrones)
- **RabbitMQ/Redis** (queue de tâches)

#### Hébergement et Déploiement
- **Frontend**: Vercel (Next.js optimisé) ou Netlify
- **Backend/API**: Railway, Render, ou DigitalOcean
- **Scraping Service**: DigitalOcean Droplet ou AWS EC2
- **Base de données**: Supabase, Railway, ou AWS RDS
- **CDN**: Cloudflare (gratuit + protection)
- **Storage Images**: Cloudinary ou AWS S3

---

## 🤖 Stratégie de Collecte de Données

### Approche Hybride (Recommandée)

#### 1. Web Scraping Automatisé
**Avantages**:
- Automatisation complète
- Données en temps réel
- Indépendance

**Défis**:
- Maintenance (sites changent)
- Risque de blocage
- Légalité (zone grise)

**Bonnes Pratiques**:
```python
# Exemple de configuration éthique
SCRAPING_RULES = {
    'rate_limit': '1 request per 2 seconds',
    'user_agent': 'TechPriceTN Bot (+https://votresite.tn/bot)',
    'respect_robots_txt': True,
    'cache_duration': 6,  # heures
    'max_concurrent': 2,  # requêtes simultanées par site
    'retry_policy': 'exponential_backoff'
}
```

#### 2. APIs Officielles (Prioritaire)
- Contacter les sites pour partenariats
- Flux de données officiels
- Programmes d'affiliation

#### 3. Intégration Manuelle (Bootstrap)
- Import CSV initial
- Validation et nettoyage
- Base de données produits

### Fréquence de Mise à Jour
- **Produits populaires**: Toutes les 6 heures
- **Catalogue général**: 1 fois par jour
- **Nouveautés**: 3 fois par jour
- **Promotions**: Toutes les 4 heures

### Pipeline de Traitement

```
1. SCRAPING
   ↓
2. EXTRACTION (nom, prix, specs)
   ↓
3. NORMALISATION (unification format)
   ↓
4. MATCHING (déduplication produits)
   ↓
5. VALIDATION (cohérence prix)
   ↓
6. STOCKAGE (DB)
   ↓
7. INDEXATION (recherche)
```

---

## 🔍 Optimisation SEO

### SEO Technique

#### 1. Performance
- **Core Web Vitals**:
  - LCP < 2.5s
  - FID < 100ms
  - CLS < 0.1
- **Images**: WebP, lazy loading, srcset
- **Code**: Code splitting, tree shaking
- **Hosting**: CDN global

#### 2. Structure HTML
```html
<!-- Exemple page produit -->
<!DOCTYPE html>
<html lang="fr">
<head>
  <title>iPhone 15 Pro Prix Tunisie - Comparer les Prix | VotreSite</title>
  <meta name="description" content="Comparez les prix de l'iPhone 15 Pro en Tunisie. Prix à partir de 3499 TND. Trouvez les meilleures offres chez Tunisianet, MyTek et plus.">
  <link rel="canonical" href="https://votresite.tn/smartphones/apple-iphone-15-pro">

  <!-- Open Graph -->
  <meta property="og:title" content="iPhone 15 Pro Prix Tunisie">
  <meta property="og:image" content="https://votresite.tn/images/iphone15pro.jpg">

  <!-- Schema.org (Product) -->
  <script type="application/ld+json">
  {
    "@context": "https://schema.org/",
    "@type": "Product",
    "name": "iPhone 15 Pro",
    "offers": {
      "@type": "AggregateOffer",
      "lowPrice": "3499",
      "highPrice": "4299",
      "priceCurrency": "TND",
      "offerCount": "5"
    }
  }
  </script>
</head>
```

#### 3. URLs Optimisées
```
✅ BIEN:
/smartphones/apple-iphone-15-pro
/ordinateurs-portables/dell-xps-13
/prix/samsung-galaxy-s24

❌ ÉVITER:
/product?id=12345
/p/12345
/item/abc123
```

### SEO Contenu

#### Mots-clés Prioritaires (Tunisie)
```
- "prix [produit] tunisie"
- "[produit] tunisie prix"
- "acheter [produit] tunisie"
- "comparateur prix tech tunisie"
- "meilleur prix [marque]"
- "[produit] pas cher tunisie"
```

#### Pages SEO Stratégiques
1. **Pages Catégories**:
   - /smartphones
   - /ordinateurs-portables
   - /pc-gaming

2. **Pages Marques**:
   - /marques/apple
   - /marques/samsung
   - /marques/dell

3. **Pages Guides**:
   - /guide/meilleur-smartphone-2024
   - /guide/choisir-pc-portable
   - /comparatif/iphone-vs-samsung

4. **Pages Locales**:
   - /tunisie (page principale)
   - Blog sur l'actualité tech en Tunisie

#### Contenu Unique
- **Descriptions produits** réécrites (pas de copier-coller)
- **Guides d'achat** par catégorie
- **Comparatifs** détaillés
- **Blog** actualité tech Tunisie
- **FAQ** par produit

### Linking Interne
```
Structure en silo:

Accueil
├── Smartphones
│   ├── Apple
│   │   ├── iPhone 15 Pro
│   │   └── iPhone 15
│   └── Samsung
│       ├── Galaxy S24
│       └── Galaxy S24 Ultra
└── Ordinateurs
    ├── Portables
    └── Bureau
```

---

## 🎨 Design et UX

### Principes de Design

#### 1. Mobile-First
- 70%+ du trafic tunisien est mobile
- Interface tactile optimisée
- Performance sur connexion lente

#### 2. Simplicité
- 3 clics maximum pour trouver un produit
- Recherche proéminente
- Filtres clairs

#### 3. Confiance
- Badges "Dernière mise à jour"
- Liens directs vers marchands
- Avis utilisateurs
- Mentions légales claires

### Wireframes Clés

#### Page d'Accueil
```
+----------------------------------+
|  LOGO      [Recherche...]    🔔  |
+----------------------------------+
| 📱 Smartphones | 💻 PC | 🎧 Audio|
+----------------------------------+
|                                  |
|   🔥 MEILLEURES OFFRES DU JOUR  |
|                                  |
| [Produit 1]  [Produit 2]  [...] |
|  -25%         -15%               |
+----------------------------------+
|  CATÉGORIES POPULAIRES          |
|  [Grid de catégories]           |
+----------------------------------+
```

#### Page Produit
```
+----------------------------------+
| Accueil > Smartphones > iPhone15 |
+----------------------------------+
| [Image]    iPhone 15 Pro 256GB   |
|            ⭐⭐⭐⭐⭐ (324 avis)    |
|            À partir de 3499 TND  |
|                                  |
| [Comparer 5 offres ▼]           |
| +------------------------------+ |
| | Tunisianet    3499 TND  [>] | |
| | MyTek         3599 TND  [>] | |
| | ...                         | |
| +------------------------------+ |
|                                  |
| [Graphique historique prix]     |
| [🔔 Créer une alerte prix]      |
|                                  |
| SPÉCIFICATIONS TECHNIQUES        |
| [Tableau détaillé]              |
+----------------------------------+
```

### Palette de Couleurs Suggérée
```css
:root {
  /* Primaire - Tech/Confiance */
  --primary: #2563eb;      /* Bleu */
  --primary-dark: #1e40af;

  /* Secondaire - Promotions */
  --secondary: #dc2626;    /* Rouge */

  /* Accents */
  --success: #16a34a;      /* Vert - bon prix */
  --warning: #f59e0b;      /* Orange - prix moyen */

  /* Neutrals */
  --bg: #ffffff;
  --bg-secondary: #f8fafc;
  --text: #1e293b;
  --text-muted: #64748b;
}
```

---

## 📅 Planning et Phases

### Phase 1: MVP (8-10 semaines)

#### Semaines 1-2: Foundation
- [ ] Setup infrastructure (Next.js, DB, hosting)
- [ ] Design système et composants UI
- [ ] Architecture base de données
- [ ] Configuration CI/CD

#### Semaines 3-4: Scraping & Data
- [ ] Développer 3 scrapers prioritaires (Tunisianet, MyTek, Mega PC)
- [ ] Pipeline de traitement données
- [ ] Système de matching produits
- [ ] Import initial catalogue (~1000 produits)

#### Semaines 5-6: Frontend Core
- [ ] Page d'accueil
- [ ] Page catégories
- [ ] Page produit
- [ ] Recherche et filtres
- [ ] Design responsive

#### Semaines 7-8: Fonctionnalités
- [ ] Comparaison produits
- [ ] Historique prix
- [ ] Alertes email
- [ ] SEO on-page
- [ ] Analytics

#### Semaines 9-10: Tests & Launch
- [ ] Tests utilisateurs
- [ ] Optimisation performance
- [ ] SEO technique
- [ ] Contenus initiaux
- [ ] **🚀 LANCEMENT BETA**

### Phase 2: Growth (3 mois)
- [ ] 5+ marchands supplémentaires
- [ ] Comptes utilisateurs
- [ ] Application mobile (PWA)
- [ ] Programme d'affiliation
- [ ] Marketing et SEO contenu

### Phase 3: Scale (6 mois)
- [ ] API publique
- [ ] Extension navigateur
- [ ] Machine learning (recommandations)
- [ ] Expansion catégories
- [ ] Monétisation avancée

---

## ⚖️ Aspects Légaux

### Web Scraping en Tunisie

#### Légalité
⚠️ **Zone grise juridique** en Tunisie
- Pas de législation spécifique sur le scraping
- Respecter les CGU des sites
- Privilégier les partenariats officiels

#### Bonnes Pratiques Légales
1. **Robots.txt**: Toujours respecter
2. **Rate Limiting**: Ne pas surcharger les serveurs
3. **Attribution**: Mentionner la source des prix
4. **Données personnelles**: Ne jamais scraper d'infos utilisateurs
5. **Copyright**: Ne pas copier descriptions/images (ou demander permission)

#### Protection du Site
```
# robots.txt de votre site
User-agent: *
Disallow: /api/
Disallow: /admin/

# Permettre les bots SEO
User-agent: Googlebot
Allow: /

User-agent: Bingbot
Allow: /
```

### Mentions Légales Requises
- **Propriétaire du site**
- **Hébergeur**
- **Contact**
- **Politique de confidentialité** (RGPD-like)
- **Cookies**
- **Conditions d'utilisation**
- **Disclaimer**: "Prix indicatifs, vérifier sur le site marchand"

---

## 💰 Modèle de Monétisation

### Revenus Principaux
1. **Affiliation** (70% revenus)
   - Commission par clic/vente
   - Programmes existants (Amazon, etc.)
   - Deals directs avec marchands tunisiens

2. **Publicité** (20% revenus)
   - Google AdSense
   - Display ads
   - Sponsored listings

3. **Partenariats** (10% revenus)
   - Marchands premium (meilleur placement)
   - Data insights pour fabricants
   - White label pour revendeurs

---

## 📊 KPIs à Suivre

### Trafic
- Visiteurs uniques/mois
- Pages vues
- Taux de rebond
- Temps sur site

### Engagement
- Recherches/utilisateur
- Produits comparés
- Alertes créées
- Clics vers marchands

### Business
- CTR affiliation
- Taux de conversion
- Revenu par visiteur
- Coût d'acquisition

### Technique
- Uptime (>99.9%)
- Temps de réponse API
- Taux de succès scraping
- Freshness des prix

---

## 🚀 Prochaines Étapes Immédiates

### Actions Prioritaires

1. **Validation du Concept**
   - [ ] Analyser 5 sites tunisiens manuellement
   - [ ] Lister 100 produits populaires
   - [ ] Vérifier faisabilité technique scraping

2. **Setup Technique**
   - [ ] Choisir stack définitif
   - [ ] Créer repository GitHub
   - [ ] Setup environnement dev

3. **MVP Scope**
   - [ ] Définir 3 catégories initiales
   - [ ] Sélectionner 3-5 marchands prioritaires
   - [ ] Créer backlog détaillé

4. **Design**
   - [ ] Wireframes principales pages
   - [ ] Mockups haute-fidélité
   - [ ] Design system/composants

5. **Legal**
   - [ ] Consulter avocat (scraping)
   - [ ] Rédiger CGU
   - [ ] Contact marchands pour partenariats

---

## 📚 Ressources et Technologies

### Documentation Utile
- [Next.js Documentation](https://nextjs.org/docs)
- [Scrapy Tutorial](https://docs.scrapy.org/en/latest/intro/tutorial.html)
- [SEO Starter Guide](https://developers.google.com/search/docs/fundamentals/seo-starter-guide)
- [Schema.org Product](https://schema.org/Product)

### Outils Recommandés
- **Design**: Figma
- **Analytics**: Google Analytics 4, Plausible
- **SEO**: Google Search Console, Semrush
- **Monitoring**: Sentry, UptimeRobot
- **Testing**: Playwright, Jest
- **CI/CD**: GitHub Actions

---

## 📝 Notes Importantes

### ⚠️ Risques Identifiés
1. **Technique**: Sites bloquent le scraping → Solution: rotation IPs, partenariats
2. **Légal**: Contestation des marchands → Solution: approche collaborative
3. **Business**: Marchands refusent affiliation → Solution: diversifier revenus
4. **Concurrence**: Grands acteurs (Google Shopping) → Solution: niche locale

### ✅ Avantages Compétitifs
- **Local-first**: Spécialisé marché tunisien
- **Dinar tunisien**: Pas de conversion devise
- **Disponibilité locale**: Stock réel en Tunisie
- **Langue**: Français + Arabe (Phase 2)
- **Support**: Service client local

---

## 🎯 Vision Long Terme

### An 1
- 10,000+ produits
- 50,000 visiteurs/mois
- Top 3 Google pour mots-clés principaux

### An 2
- Expansion : électroménager, mode
- Application mobile native
- 200,000 visiteurs/mois
- Rentabilité

### An 3
- Leader marché tunisien
- Expansion Maghreb (Algérie, Maroc)
- Équipe de 5-10 personnes

---

**Document créé le**: 23 Novembre 2025
**Version**: 1.0
**Auteur**: Cahier des charges - Comparateur Prix Tech Tunisie

