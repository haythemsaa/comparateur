"""
Tunisianet Scraper - Leader du marché tech en Tunisie
Site: https://www.tunisianet.com.tn
"""

from typing import List, Optional
from .base_scraper import BaseScraper, ScrapedProduct
from loguru import logger
import re


class TunisianetScraper(BaseScraper):
    """
    Scraper pour Tunisianet

    Structure du site:
    - Catégories: /informatique/ordinateurs-portables
    - Produits: /ordinateurs-portables/product-name.html
    """

    # Configuration catégories prioritaires
    CATEGORIES = {
        'smartphones': '/telephonie/smartphones',
        'laptops': '/informatique/ordinateurs-portables',
        'desktops': '/informatique/ordinateurs-de-bureau',
        'components': '/composants-informatique',
        'tablets': '/tablettes',
        'smartwatches': '/montres-connectees',
        'headphones': '/audio/casques-ecouteurs',
        'gaming': '/gaming',
    }

    def __init__(self):
        super().__init__(
            merchant_name="Tunisianet",
            base_url="https://www.tunisianet.com.tn",
            rate_limit=2.0,  # 2 secondes entre requêtes
        )

    def get_category_urls(self) -> List[str]:
        """Retourne les URLs de catégories à scraper"""
        return [f"{self.base_url}{cat}" for cat in self.CATEGORIES.values()]

    def scrape_category(self, category_url: str) -> List[str]:
        """
        Scrape une catégorie et retourne les URLs des produits
        Gère la pagination automatiquement
        """
        product_urls = []
        page = 1

        while True:
            # URL de pagination
            if page == 1:
                url = category_url
            else:
                url = f"{category_url}?page={page}"

            soup = self.fetch_page(url)
            if not soup:
                break

            # Trouver les liens produits
            # Tunisianet utilise: <a class="product-name" href="/product-url">
            products = soup.select('a.product-name, h3.product-title a')

            if not products:
                logger.debug(f"No products found on page {page}, stopping")
                break

            for product in products:
                href = product.get('href')
                if href:
                    # Construire URL complète
                    if href.startswith('http'):
                        product_url = href
                    else:
                        product_url = f"{self.base_url}{href}"

                    product_urls.append(product_url)

            logger.debug(f"Page {page}: found {len(products)} products")

            # Vérifier s'il y a une page suivante
            next_page = soup.select_one('a.next, a[rel="next"]')
            if not next_page:
                break

            page += 1

        return product_urls

    def scrape_product(self, product_url: str) -> Optional[ScrapedProduct]:
        """Scrape une page produit Tunisianet"""
        soup = self.fetch_page(product_url)
        if not soup:
            return None

        try:
            # 1. NOM DU PRODUIT
            name_elem = soup.select_one('h1.product-name, h1[itemprop="name"]')
            if not name_elem:
                logger.warning(f"No product name found: {product_url}")
                return None
            name = self.clean_text(name_elem.get_text())

            # 2. PRIX
            # Tunisianet: <span class="price" itemprop="price">1,299.000 TND</span>
            price_elem = soup.select_one(
                'span[itemprop="price"], '
                'span.current-price span.price, '
                '.product-price .current-price'
            )
            if not price_elem:
                logger.warning(f"No price found for {name}")
                return None

            price_text = price_elem.get_text()
            price = self.extract_price(price_text)
            if not price:
                return None

            # 3. PRIX ORIGINAL (si promo)
            original_price = None
            original_price_elem = soup.select_one('span.regular-price, .old-price')
            if original_price_elem:
                original_price = self.extract_price(original_price_elem.get_text())

            # 4. IMAGE
            image_url = None
            image_elem = soup.select_one('img[itemprop="image"], .product-cover img')
            if image_elem:
                image_url = image_elem.get('src') or image_elem.get('data-src')
                if image_url and not image_url.startswith('http'):
                    image_url = f"{self.base_url}{image_url}"

            # 5. DISPONIBILITÉ
            availability = "unknown"
            stock_elem = soup.select_one('.product-availability, [itemprop="availability"]')
            if stock_elem:
                stock_text = stock_elem.get_text().lower()
                if 'en stock' in stock_text or 'disponible' in stock_text:
                    availability = "in_stock"
                elif 'rupture' in stock_text or 'indisponible' in stock_text:
                    availability = "out_of_stock"

            # 6. CATÉGORIE (depuis fil d'ariane)
            category = None
            breadcrumb = soup.select('.breadcrumb a, nav[aria-label="breadcrumb"] a')
            if len(breadcrumb) >= 2:
                category = self.clean_text(breadcrumb[-2].get_text())

            # 7. MARQUE
            brand = None
            brand_elem = soup.select_one('[itemprop="brand"], .product-manufacturer')
            if brand_elem:
                brand = self.clean_text(brand_elem.get_text())
            else:
                # Extraire de l'URL ou du nom
                brand_match = re.match(r'^([A-Za-z]+)', name)
                if brand_match:
                    brand = brand_match.group(1)

            # 8. DESCRIPTION
            description = None
            desc_elem = soup.select_one(
                '.product-description, '
                '[itemprop="description"], '
                '#description .rte-content'
            )
            if desc_elem:
                description = self.clean_text(desc_elem.get_text())[:1000]  # Limiter

            # 9. SPÉCIFICATIONS TECHNIQUES
            specifications = {}
            spec_table = soup.select('.product-features tr, .data-sheet tr')
            for row in spec_table:
                cells = row.find_all(['th', 'td'])
                if len(cells) >= 2:
                    key = self.clean_text(cells[0].get_text())
                    value = self.clean_text(cells[1].get_text())
                    if key and value:
                        specifications[key] = value

            # 10. EAN / Référence
            ean = None
            ean_elem = soup.select_one('[itemprop="sku"], .product-reference')
            if ean_elem:
                ean = self.clean_text(ean_elem.get_text())

            # CRÉER L'OBJET PRODUIT
            product = ScrapedProduct(
                name=name,
                price=price,
                url=product_url,
                merchant=self.merchant_name,
                original_price=original_price,
                image_url=image_url,
                availability=availability,
                category=category,
                brand=brand,
                ean=ean,
                description=description,
                specifications=specifications if specifications else None
            )

            return product

        except Exception as e:
            logger.error(f"Error parsing product {product_url}: {e}")
            return None


# === EXEMPLE D'UTILISATION ===
if __name__ == "__main__":
    # Configuration du logger
    logger.add("logs/tunisianet_{time}.log", rotation="1 day")

    # Initialiser le scraper
    scraper = TunisianetScraper()

    # Test: scraper 10 produits
    products = scraper.scrape_all(limit=10)

    # Afficher résultats
    print(f"\n✅ Scraped {len(products)} products from Tunisianet\n")
    for p in products[:5]:  # Afficher 5 premiers
        print(f"- {p.name}")
        print(f"  Prix: {p.price} TND")
        print(f"  URL: {p.url}")
        print()
