"""
MyTek Scraper - Site spécialisé high-tech en Tunisie
Site: https://www.mytek.tn
"""

from typing import List, Optional
from .base_scraper import BaseScraper, ScrapedProduct
from loguru import logger
import re


class MytekScraper(BaseScraper):
    """Scraper pour MyTek"""

    CATEGORIES = {
        'smartphones': '/smartphones',
        'laptops': '/pc-portables',
        'tablets': '/tablettes',
        'smartwatches': '/montres-connectees',
        'accessories': '/accessoires-smartphones',
        'gaming': '/gaming',
        'audio': '/audio',
    }

    def __init__(self):
        super().__init__(
            merchant_name="MyTek",
            base_url="https://www.mytek.tn",
            rate_limit=2.0,
        )

    def get_category_urls(self) -> List[str]:
        return [f"{self.base_url}{cat}" for cat in self.CATEGORIES.values()]

    def scrape_category(self, category_url: str) -> List[str]:
        """Scrape catégorie MyTek avec pagination"""
        product_urls = []
        page = 1

        while True:
            # MyTek pagination: ?page=2
            url = f"{category_url}?page={page}" if page > 1 else category_url

            soup = self.fetch_page(url)
            if not soup:
                break

            # Sélecteurs MyTek pour produits
            products = soup.select('.product-item a.product-link, .product-miniature a')

            if not products:
                break

            for product in products:
                href = product.get('href')
                if href and '/product/' in href or '.html' in href:
                    if not href.startswith('http'):
                        href = f"{self.base_url}{href}"
                    product_urls.append(href)

            # Chercher pagination
            next_btn = soup.select_one('a[rel="next"], .pagination .next')
            if not next_btn:
                break

            page += 1

        return product_urls

    def scrape_product(self, product_url: str) -> Optional[ScrapedProduct]:
        """Scrape produit MyTek"""
        soup = self.fetch_page(product_url)
        if not soup:
            return None

        try:
            # Nom
            name_elem = soup.select_one('h1.product-title, h1[itemprop="name"]')
            if not name_elem:
                return None
            name = self.clean_text(name_elem.get_text())

            # Prix
            price_elem = soup.select_one(
                '.product-price .price, '
                'span[itemprop="price"], '
                '.current-price-value'
            )
            if not price_elem:
                return None

            price = self.extract_price(price_elem.get_text())
            if not price:
                return None

            # Prix original
            original_price = None
            old_price_elem = soup.select_one('.regular-price, .old-price-value')
            if old_price_elem:
                original_price = self.extract_price(old_price_elem.get_text())

            # Image
            image_url = None
            img_elem = soup.select_one('.product-cover img, img[itemprop="image"]')
            if img_elem:
                image_url = img_elem.get('src') or img_elem.get('data-src')
                if image_url and not image_url.startswith('http'):
                    image_url = f"{self.base_url}{image_url}"

            # Disponibilité
            availability = "unknown"
            stock_elem = soup.select_one('.product-availability, .stock-info')
            if stock_elem:
                stock_text = stock_elem.get_text().lower()
                if 'en stock' in stock_text:
                    availability = "in_stock"
                elif 'rupture' in stock_text:
                    availability = "out_of_stock"

            # Marque
            brand = None
            brand_elem = soup.select_one('.product-manufacturer, [itemprop="brand"]')
            if brand_elem:
                brand_text = brand_elem.get_text() if hasattr(brand_elem, 'get_text') else brand_elem.get('content')
                brand = self.clean_text(brand_text) if brand_text else None

            # Catégorie
            category = None
            breadcrumb = soup.select('.breadcrumb a')
            if len(breadcrumb) >= 2:
                category = self.clean_text(breadcrumb[-2].get_text())

            # Description
            description = None
            desc_elem = soup.select_one('.product-description, [itemprop="description"]')
            if desc_elem:
                description = self.clean_text(desc_elem.get_text())[:1000]

            # Specs
            specifications = {}
            spec_rows = soup.select('.product-features .feature, .data-sheet dd')
            for row in spec_rows:
                label = row.select_one('.label, dt')
                value = row.select_one('.value, dd')
                if label and value:
                    specifications[self.clean_text(label.get_text())] = self.clean_text(value.get_text())

            return ScrapedProduct(
                name=name,
                price=price,
                url=product_url,
                merchant=self.merchant_name,
                original_price=original_price,
                image_url=image_url,
                availability=availability,
                category=category,
                brand=brand,
                description=description,
                specifications=specifications if specifications else None
            )

        except Exception as e:
            logger.error(f"Error parsing MyTek product {product_url}: {e}")
            return None


if __name__ == "__main__":
    logger.add("logs/mytek_{time}.log", rotation="1 day")
    scraper = MytekScraper()
    products = scraper.scrape_all(limit=5)
    print(f"✅ Scraped {len(products)} products from MyTek")
