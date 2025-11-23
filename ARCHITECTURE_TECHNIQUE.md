# Architecture Technique - Comparateur Prix Tech TN

## 🏗️ Stack Technologique Détaillée

### Structure du Projet

```
comparateur-prix-tn/
│
├── frontend/                    # Next.js 14 App
│   ├── app/
│   │   ├── (routes)/
│   │   │   ├── page.tsx                    # Homepage
│   │   │   ├── smartphones/
│   │   │   │   ├── page.tsx                # Liste smartphones
│   │   │   │   └── [slug]/
│   │   │   │       └── page.tsx            # Détail produit
│   │   │   ├── ordinateurs-portables/
│   │   │   ├── pc-gaming/
│   │   │   └── recherche/
│   │   │       └── page.tsx                # Page recherche
│   │   ├── api/
│   │   │   ├── products/
│   │   │   │   ├── route.ts                # GET /api/products
│   │   │   │   ├── [id]/route.ts           # GET /api/products/:id
│   │   │   │   └── search/route.ts         # GET /api/products/search
│   │   │   ├── prices/
│   │   │   │   ├── history/route.ts        # Historique prix
│   │   │   │   └── alerts/route.ts         # Alertes prix
│   │   │   └── scraping/
│   │   │       └── webhook/route.ts        # Webhook scraper
│   │   ├── components/
│   │   │   ├── ui/                         # shadcn components
│   │   │   ├── product/
│   │   │   │   ├── ProductCard.tsx
│   │   │   │   ├── ProductGrid.tsx
│   │   │   │   ├── ProductDetail.tsx
│   │   │   │   ├── PriceComparison.tsx
│   │   │   │   └── PriceHistoryChart.tsx
│   │   │   ├── search/
│   │   │   │   ├── SearchBar.tsx
│   │   │   │   ├── Filters.tsx
│   │   │   │   └── SortOptions.tsx
│   │   │   └── layout/
│   │   │       ├── Header.tsx
│   │   │       ├── Footer.tsx
│   │   │       └── Breadcrumb.tsx
│   │   ├── lib/
│   │   │   ├── db.ts                       # Prisma client
│   │   │   ├── utils.ts
│   │   │   ├── seo.ts                      # SEO utilities
│   │   │   └── analytics.ts
│   │   └── styles/
│   │       └── globals.css
│   ├── prisma/
│   │   └── schema.prisma
│   ├── public/
│   │   ├── images/
│   │   └── robots.txt
│   ├── package.json
│   ├── next.config.js
│   ├── tailwind.config.js
│   └── tsconfig.json
│
├── backend-scraper/             # Python Scraping Service
│   ├── scrapers/
│   │   ├── __init__.py
│   │   ├── base_scraper.py              # Classe abstraite
│   │   ├── tunisianet_scraper.py
│   │   ├── mytek_scraper.py
│   │   ├── wikishop_scraper.py
│   │   ├── megapc_scraper.py
│   │   └── sbsinformatique_scraper.py
│   ├── processors/
│   │   ├── __init__.py
│   │   ├── product_matcher.py           # Déduplication
│   │   ├── price_normalizer.py          # Normalisation prix
│   │   ├── image_downloader.py
│   │   └── specs_parser.py              # Parse specs techniques
│   ├── scheduler/
│   │   ├── __init__.py
│   │   ├── celery_app.py
│   │   └── tasks.py                     # Tâches Celery
│   ├── database/
│   │   ├── __init__.py
│   │   ├── models.py                    # SQLAlchemy models
│   │   └── connection.py
│   ├── api/
│   │   ├── __init__.py
│   │   └── main.py                      # FastAPI server
│   ├── config/
│   │   ├── __init__.py
│   │   ├── settings.py
│   │   └── sites_config.json            # Config sites
│   ├── utils/
│   │   ├── __init__.py
│   │   ├── logger.py
│   │   └── helpers.py
│   ├── tests/
│   │   ├── test_scrapers.py
│   │   └── test_processors.py
│   ├── requirements.txt
│   ├── Dockerfile
│   └── docker-compose.yml
│
├── database/
│   └── migrations/                      # SQL migrations
│
├── docs/
│   ├── CAHIER_DES_CHARGES.md
│   ├── ARCHITECTURE_TECHNIQUE.md
│   ├── API_DOCUMENTATION.md
│   └── DEPLOYMENT_GUIDE.md
│
└── scripts/
    ├── seed_database.py
    ├── run_scraper.sh
    └── deploy.sh
```

---

## 📊 Schéma de Base de Données

### PostgreSQL Schema

```sql
-- Catégories de produits
CREATE TABLE categories (
    id SERIAL PRIMARY KEY,
    name VARCHAR(100) NOT NULL,
    slug VARCHAR(100) UNIQUE NOT NULL,
    parent_id INTEGER REFERENCES categories(id),
    description TEXT,
    icon VARCHAR(50),
    meta_title VARCHAR(200),
    meta_description VARCHAR(300),
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- Marques
CREATE TABLE brands (
    id SERIAL PRIMARY KEY,
    name VARCHAR(100) NOT NULL UNIQUE,
    slug VARCHAR(100) UNIQUE NOT NULL,
    logo_url VARCHAR(500),
    website VARCHAR(255),
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- Marchands/Revendeurs
CREATE TABLE merchants (
    id SERIAL PRIMARY KEY,
    name VARCHAR(100) NOT NULL UNIQUE,
    slug VARCHAR(100) UNIQUE NOT NULL,
    website VARCHAR(255) NOT NULL,
    logo_url VARCHAR(500),
    affiliate_program BOOLEAN DEFAULT FALSE,
    affiliate_link VARCHAR(500),
    is_active BOOLEAN DEFAULT TRUE,
    trust_score INTEGER DEFAULT 5,
    shipping_info TEXT,
    return_policy TEXT,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- Produits
CREATE TABLE products (
    id SERIAL PRIMARY KEY,
    name VARCHAR(300) NOT NULL,
    slug VARCHAR(300) UNIQUE NOT NULL,
    brand_id INTEGER REFERENCES brands(id),
    category_id INTEGER REFERENCES categories(id),
    model VARCHAR(150),
    ean VARCHAR(13),                          -- Code barre
    image_url VARCHAR(500),
    images JSONB,                             -- Array d'images
    description TEXT,
    specifications JSONB,                     -- Specs techniques

    -- Prix agrégés
    min_price DECIMAL(10, 2),
    max_price DECIMAL(10, 2),
    avg_price DECIMAL(10, 2),

    -- Statistiques
    view_count INTEGER DEFAULT 0,
    click_count INTEGER DEFAULT 0,
    alert_count INTEGER DEFAULT 0,

    -- SEO
    meta_title VARCHAR(200),
    meta_description VARCHAR(300),
    meta_keywords VARCHAR(500),

    -- Status
    is_active BOOLEAN DEFAULT TRUE,
    last_seen_at TIMESTAMP,

    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,

    -- Index pour recherche
    tsv tsvector GENERATED ALWAYS AS (
        setweight(to_tsvector('french', COALESCE(name, '')), 'A') ||
        setweight(to_tsvector('french', COALESCE(description, '')), 'B')
    ) STORED
);

-- Index pour recherche full-text
CREATE INDEX idx_products_search ON products USING GIN(tsv);
CREATE INDEX idx_products_slug ON products(slug);
CREATE INDEX idx_products_category ON products(category_id);
CREATE INDEX idx_products_brand ON products(brand_id);

-- Prix des produits chez différents marchands
CREATE TABLE product_prices (
    id SERIAL PRIMARY KEY,
    product_id INTEGER REFERENCES products(id) ON DELETE CASCADE,
    merchant_id INTEGER REFERENCES merchants(id) ON DELETE CASCADE,

    price DECIMAL(10, 2) NOT NULL,
    original_price DECIMAL(10, 2),            -- Prix avant promo
    currency VARCHAR(3) DEFAULT 'TND',

    product_url VARCHAR(1000) NOT NULL,
    availability VARCHAR(50),                 -- 'in_stock', 'out_of_stock', 'pre_order'
    delivery_time VARCHAR(100),

    is_promotion BOOLEAN DEFAULT FALSE,
    promotion_end_date TIMESTAMP,

    last_checked_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,

    UNIQUE(product_id, merchant_id)
);

CREATE INDEX idx_prices_product ON product_prices(product_id);
CREATE INDEX idx_prices_merchant ON product_prices(merchant_id);
CREATE INDEX idx_prices_price ON product_prices(price);

-- Historique des prix
CREATE TABLE price_history (
    id SERIAL PRIMARY KEY,
    product_price_id INTEGER REFERENCES product_prices(id) ON DELETE CASCADE,
    price DECIMAL(10, 2) NOT NULL,
    recorded_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

CREATE INDEX idx_price_history_product_price ON price_history(product_price_id);
CREATE INDEX idx_price_history_date ON price_history(recorded_at);

-- Utilisateurs
CREATE TABLE users (
    id SERIAL PRIMARY KEY,
    email VARCHAR(255) UNIQUE NOT NULL,
    password_hash VARCHAR(255),               -- NULL si OAuth
    name VARCHAR(150),
    avatar_url VARCHAR(500),
    email_verified BOOLEAN DEFAULT FALSE,
    provider VARCHAR(50),                     -- 'email', 'google', etc.
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    last_login_at TIMESTAMP
);

-- Alertes de prix
CREATE TABLE price_alerts (
    id SERIAL PRIMARY KEY,
    user_id INTEGER REFERENCES users(id) ON DELETE CASCADE,
    product_id INTEGER REFERENCES products(id) ON DELETE CASCADE,
    target_price DECIMAL(10, 2) NOT NULL,
    is_active BOOLEAN DEFAULT TRUE,
    notification_sent BOOLEAN DEFAULT FALSE,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    triggered_at TIMESTAMP
);

-- Favoris
CREATE TABLE user_favorites (
    id SERIAL PRIMARY KEY,
    user_id INTEGER REFERENCES users(id) ON DELETE CASCADE,
    product_id INTEGER REFERENCES products(id) ON DELETE CASCADE,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    UNIQUE(user_id, product_id)
);

-- Logs de scraping
CREATE TABLE scraping_logs (
    id SERIAL PRIMARY KEY,
    merchant_id INTEGER REFERENCES merchants(id),
    status VARCHAR(50),                       -- 'success', 'failed', 'partial'
    products_scraped INTEGER DEFAULT 0,
    errors_count INTEGER DEFAULT 0,
    error_message TEXT,
    duration_seconds INTEGER,
    started_at TIMESTAMP,
    completed_at TIMESTAMP
);

-- Vues matérialisées pour performance

-- Top produits par catégorie
CREATE MATERIALIZED VIEW mv_top_products AS
SELECT
    p.id,
    p.name,
    p.slug,
    p.category_id,
    p.min_price,
    p.view_count,
    p.click_count,
    c.name as category_name
FROM products p
JOIN categories c ON p.category_id = c.id
WHERE p.is_active = TRUE
ORDER BY p.view_count DESC, p.click_count DESC;

-- Rafraîchir toutes les heures
CREATE INDEX idx_mv_top_products_category ON mv_top_products(category_id);
```

### Prisma Schema (frontend/prisma/schema.prisma)

```prisma
datasource db {
  provider = "postgresql"
  url      = env("DATABASE_URL")
}

generator client {
  provider = "prisma-client-js"
}

model Category {
  id          Int       @id @default(autoincrement())
  name        String    @db.VarChar(100)
  slug        String    @unique @db.VarChar(100)
  parentId    Int?      @map("parent_id")
  description String?   @db.Text
  icon        String?   @db.VarChar(50)
  metaTitle   String?   @map("meta_title") @db.VarChar(200)
  metaDesc    String?   @map("meta_description") @db.VarChar(300)
  createdAt   DateTime  @default(now()) @map("created_at")
  updatedAt   DateTime  @updatedAt @map("updated_at")

  parent      Category?  @relation("CategoryTree", fields: [parentId], references: [id])
  children    Category[] @relation("CategoryTree")
  products    Product[]

  @@map("categories")
}

model Brand {
  id        Int       @id @default(autoincrement())
  name      String    @unique @db.VarChar(100)
  slug      String    @unique @db.VarChar(100)
  logoUrl   String?   @map("logo_url") @db.VarChar(500)
  website   String?   @db.VarChar(255)
  createdAt DateTime  @default(now()) @map("created_at")

  products  Product[]

  @@map("brands")
}

model Merchant {
  id               Int       @id @default(autoincrement())
  name             String    @unique @db.VarChar(100)
  slug             String    @unique @db.VarChar(100)
  website          String    @db.VarChar(255)
  logoUrl          String?   @map("logo_url") @db.VarChar(500)
  affiliateProgram Boolean   @default(false) @map("affiliate_program")
  affiliateLink    String?   @map("affiliate_link") @db.VarChar(500)
  isActive         Boolean   @default(true) @map("is_active")
  trustScore       Int       @default(5) @map("trust_score")
  shippingInfo     String?   @map("shipping_info") @db.Text
  returnPolicy     String?   @map("return_policy") @db.Text
  createdAt        DateTime  @default(now()) @map("created_at")
  updatedAt        DateTime  @updatedAt @map("updated_at")

  prices           ProductPrice[]
  scrapingLogs     ScrapingLog[]

  @@map("merchants")
}

model Product {
  id              Int       @id @default(autoincrement())
  name            String    @db.VarChar(300)
  slug            String    @unique @db.VarChar(300)
  brandId         Int?      @map("brand_id")
  categoryId      Int?      @map("category_id")
  model           String?   @db.VarChar(150)
  ean             String?   @db.VarChar(13)
  imageUrl        String?   @map("image_url") @db.VarChar(500)
  images          Json?
  description     String?   @db.Text
  specifications  Json?

  minPrice        Decimal?  @map("min_price") @db.Decimal(10, 2)
  maxPrice        Decimal?  @map("max_price") @db.Decimal(10, 2)
  avgPrice        Decimal?  @map("avg_price") @db.Decimal(10, 2)

  viewCount       Int       @default(0) @map("view_count")
  clickCount      Int       @default(0) @map("click_count")
  alertCount      Int       @default(0) @map("alert_count")

  metaTitle       String?   @map("meta_title") @db.VarChar(200)
  metaDescription String?   @map("meta_description") @db.VarChar(300)
  metaKeywords    String?   @map("meta_keywords") @db.VarChar(500)

  isActive        Boolean   @default(true) @map("is_active")
  lastSeenAt      DateTime? @map("last_seen_at")
  createdAt       DateTime  @default(now()) @map("created_at")
  updatedAt       DateTime  @updatedAt @map("updated_at")

  brand           Brand?    @relation(fields: [brandId], references: [id])
  category        Category? @relation(fields: [categoryId], references: [id])
  prices          ProductPrice[]
  alerts          PriceAlert[]
  favorites       UserFavorite[]

  @@index([slug])
  @@index([categoryId])
  @@index([brandId])
  @@map("products")
}

model ProductPrice {
  id               Int       @id @default(autoincrement())
  productId        Int       @map("product_id")
  merchantId       Int       @map("merchant_id")

  price            Decimal   @db.Decimal(10, 2)
  originalPrice    Decimal?  @map("original_price") @db.Decimal(10, 2)
  currency         String    @default("TND") @db.VarChar(3)

  productUrl       String    @map("product_url") @db.VarChar(1000)
  availability     String?   @db.VarChar(50)
  deliveryTime     String?   @map("delivery_time") @db.VarChar(100)

  isPromotion      Boolean   @default(false) @map("is_promotion")
  promotionEndDate DateTime? @map("promotion_end_date")

  lastCheckedAt    DateTime  @default(now()) @map("last_checked_at")
  createdAt        DateTime  @default(now()) @map("created_at")
  updatedAt        DateTime  @updatedAt @map("updated_at")

  product          Product   @relation(fields: [productId], references: [id], onDelete: Cascade)
  merchant         Merchant  @relation(fields: [merchantId], references: [id], onDelete: Cascade)
  history          PriceHistory[]

  @@unique([productId, merchantId])
  @@index([productId])
  @@index([merchantId])
  @@index([price])
  @@map("product_prices")
}

model PriceHistory {
  id             Int          @id @default(autoincrement())
  productPriceId Int          @map("product_price_id")
  price          Decimal      @db.Decimal(10, 2)
  recordedAt     DateTime     @default(now()) @map("recorded_at")

  productPrice   ProductPrice @relation(fields: [productPriceId], references: [id], onDelete: Cascade)

  @@index([productPriceId])
  @@index([recordedAt])
  @@map("price_history")
}

model User {
  id            Int       @id @default(autoincrement())
  email         String    @unique @db.VarChar(255)
  passwordHash  String?   @map("password_hash") @db.VarChar(255)
  name          String?   @db.VarChar(150)
  avatarUrl     String?   @map("avatar_url") @db.VarChar(500)
  emailVerified Boolean   @default(false) @map("email_verified")
  provider      String?   @db.VarChar(50)
  createdAt     DateTime  @default(now()) @map("created_at")
  lastLoginAt   DateTime? @map("last_login_at")

  alerts        PriceAlert[]
  favorites     UserFavorite[]

  @@map("users")
}

model PriceAlert {
  id               Int       @id @default(autoincrement())
  userId           Int       @map("user_id")
  productId        Int       @map("product_id")
  targetPrice      Decimal   @map("target_price") @db.Decimal(10, 2)
  isActive         Boolean   @default(true) @map("is_active")
  notificationSent Boolean   @default(false) @map("notification_sent")
  createdAt        DateTime  @default(now()) @map("created_at")
  triggeredAt      DateTime? @map("triggered_at")

  user             User      @relation(fields: [userId], references: [id], onDelete: Cascade)
  product          Product   @relation(fields: [productId], references: [id], onDelete: Cascade)

  @@map("price_alerts")
}

model UserFavorite {
  id        Int      @id @default(autoincrement())
  userId    Int      @map("user_id")
  productId Int      @map("product_id")
  createdAt DateTime @default(now()) @map("created_at")

  user      User     @relation(fields: [userId], references: [id], onDelete: Cascade)
  product   Product  @relation(fields: [productId], references: [id], onDelete: Cascade)

  @@unique([userId, productId])
  @@map("user_favorites")
}

model ScrapingLog {
  id              Int       @id @default(autoincrement())
  merchantId      Int?      @map("merchant_id")
  status          String    @db.VarChar(50)
  productsScraped Int       @default(0) @map("products_scraped")
  errorsCount     Int       @default(0) @map("errors_count")
  errorMessage    String?   @map("error_message") @db.Text
  durationSeconds Int?      @map("duration_seconds")
  startedAt       DateTime? @map("started_at")
  completedAt     DateTime? @map("completed_at")

  merchant        Merchant? @relation(fields: [merchantId], references: [id])

  @@map("scraping_logs")
}
```

---

## 🔧 Configuration Environnement

### .env.example

```env
# Database
DATABASE_URL="postgresql://user:password@localhost:5432/comparateur_prix"
REDIS_URL="redis://localhost:6379"

# NextJS
NEXT_PUBLIC_APP_URL="http://localhost:3000"
NEXT_PUBLIC_API_URL="http://localhost:8000"

# Auth (NextAuth.js)
NEXTAUTH_URL="http://localhost:3000"
NEXTAUTH_SECRET="your-secret-key-here"

# Email (Resend ou SendGrid)
EMAIL_FROM="noreply@votresite.tn"
RESEND_API_KEY="re_..."

# Analytics
GOOGLE_ANALYTICS_ID="G-XXXXXXXXXX"
GOOGLE_SEARCH_CONSOLE_ID="..."

# Storage (Cloudinary)
CLOUDINARY_CLOUD_NAME="..."
CLOUDINARY_API_KEY="..."
CLOUDINARY_API_SECRET="..."

# Scraping Service
SCRAPER_API_KEY="your-scraper-api-key"
PROXY_URL="http://proxy:8080" # Optionnel

# Monitoring
SENTRY_DSN="https://..."
```

---

## 🐳 Docker Configuration

### docker-compose.yml

```yaml
version: '3.8'

services:
  # PostgreSQL Database
  postgres:
    image: postgres:16-alpine
    container_name: comparateur_db
    environment:
      POSTGRES_USER: comparateur
      POSTGRES_PASSWORD: password_secure
      POSTGRES_DB: comparateur_prix
    ports:
      - "5432:5432"
    volumes:
      - postgres_data:/var/lib/postgresql/data
      - ./database/init.sql:/docker-entrypoint-initdb.d/init.sql
    healthcheck:
      test: ["CMD-SHELL", "pg_isready -U comparateur"]
      interval: 10s
      timeout: 5s
      retries: 5

  # Redis Cache
  redis:
    image: redis:7-alpine
    container_name: comparateur_redis
    ports:
      - "6379:6379"
    volumes:
      - redis_data:/data
    command: redis-server --appendonly yes

  # Python Scraping Service
  scraper:
    build:
      context: ./backend-scraper
      dockerfile: Dockerfile
    container_name: comparateur_scraper
    environment:
      DATABASE_URL: postgresql://comparateur:password_secure@postgres:5432/comparateur_prix
      REDIS_URL: redis://redis:6379
    depends_on:
      postgres:
        condition: service_healthy
      redis:
        condition: service_started
    volumes:
      - ./backend-scraper:/app
      - scraper_logs:/app/logs
    command: celery -A scheduler.celery_app worker --loglevel=info

  # Celery Beat (Scheduler)
  celery-beat:
    build:
      context: ./backend-scraper
      dockerfile: Dockerfile
    container_name: comparateur_celery_beat
    environment:
      DATABASE_URL: postgresql://comparateur:password_secure@postgres:5432/comparateur_prix
      REDIS_URL: redis://redis:6379
    depends_on:
      - postgres
      - redis
    command: celery -A scheduler.celery_app beat --loglevel=info

  # FastAPI (Scraper API)
  scraper-api:
    build:
      context: ./backend-scraper
      dockerfile: Dockerfile
    container_name: comparateur_scraper_api
    ports:
      - "8000:8000"
    environment:
      DATABASE_URL: postgresql://comparateur:password_secure@postgres:5432/comparateur_prix
      REDIS_URL: redis://redis:6379
    depends_on:
      - postgres
      - redis
    command: uvicorn api.main:app --host 0.0.0.0 --port 8000 --reload

volumes:
  postgres_data:
  redis_data:
  scraper_logs:
```

---

## 📦 Technologies & Dépendances

### Frontend (package.json)

```json
{
  "name": "comparateur-prix-tn",
  "version": "1.0.0",
  "private": true,
  "scripts": {
    "dev": "next dev",
    "build": "next build",
    "start": "next start",
    "lint": "next lint",
    "db:push": "prisma db push",
    "db:studio": "prisma studio"
  },
  "dependencies": {
    "next": "^14.2.0",
    "react": "^18.3.0",
    "react-dom": "^18.3.0",
    "@prisma/client": "^5.18.0",
    "@tanstack/react-query": "^5.51.0",
    "axios": "^1.7.0",
    "zustand": "^4.5.0",
    "react-hook-form": "^7.52.0",
    "zod": "^3.23.0",
    "@hookform/resolvers": "^3.9.0",
    "recharts": "^2.12.0",
    "date-fns": "^3.6.0",
    "clsx": "^2.1.0",
    "tailwind-merge": "^2.4.0",
    "lucide-react": "^0.414.0",
    "next-themes": "^0.3.0",
    "sharp": "^0.33.0"
  },
  "devDependencies": {
    "typescript": "^5.5.0",
    "@types/node": "^20.14.0",
    "@types/react": "^18.3.0",
    "@types/react-dom": "^18.3.0",
    "prisma": "^5.18.0",
    "tailwindcss": "^3.4.0",
    "postcss": "^8.4.0",
    "autoprefixer": "^10.4.0",
    "eslint": "^8.57.0",
    "eslint-config-next": "14.2.0"
  }
}
```

### Backend Scraper (requirements.txt)

```txt
# Web Scraping
scrapy==2.11.0
beautifulsoup4==4.12.3
lxml==5.2.2
requests==2.32.3
playwright==1.45.0
selenium==4.22.0

# Async & Tasks
celery==5.4.0
redis==5.0.7
flower==2.0.1

# Database
SQLAlchemy==2.0.31
psycopg2-binary==2.9.9
alembic==1.13.2

# API
fastapi==0.111.0
uvicorn[standard]==0.30.1
pydantic==2.8.2
pydantic-settings==2.3.4

# Utils
python-dotenv==1.0.1
pytz==2024.1
python-dateutil==2.9.0
pillow==10.4.0
fuzzywuzzy==0.18.0
python-Levenshtein==0.25.1

# Monitoring & Logging
loguru==0.7.2
sentry-sdk==2.7.1

# Testing
pytest==8.2.2
pytest-asyncio==0.23.7
pytest-cov==5.0.0
```

---

Cette architecture est scalable, maintenable et optimisée pour le SEO. Voulez-vous que je développe maintenant les scripts de scraping ?
