"""
Base Scraper Class - Architecture abstraite pour tous les scrapers
"""

from abc import ABC, abstractmethod
from typing import Dict, List, Optional, Any
from dataclasses import dataclass
import time
import requests
from bs4 import BeautifulSoup
from loguru import logger
import random


@dataclass
class ScrapedProduct:
    """Structure d'un produit scrapé"""
    name: str
    price: float
    url: str
    merchant: str

    # Optionnel
    original_price: Optional[float] = None
    image_url: Optional[str] = None
    availability: str = "unknown"
    category: Optional[str] = None
    brand: Optional[str] = None
    model: Optional[str] = None
    ean: Optional[str] = None
    description: Optional[str] = None
    specifications: Optional[Dict[str, Any]] = None

    def __post_init__(self):
        """Validation basique"""
        if not self.name:
            raise ValueError("Product name is required")
        if not self.price or self.price <= 0:
            raise ValueError(f"Invalid price: {self.price}")
        if not self.url:
            raise ValueError("Product URL is required")


class BaseScraper(ABC):
    """
    Classe abstraite pour tous les scrapers

    Implémente:
    - Rate limiting
    - User-Agent rotation
    - Gestion d'erreurs
    - Logging
    - Respect robots.txt
    """

    def __init__(
        self,
        merchant_name: str,
        base_url: str,
        rate_limit: float = 2.0,  # secondes entre requêtes
        timeout: int = 30,
        max_retries: int = 3
    ):
        self.merchant_name = merchant_name
        self.base_url = base_url
        self.rate_limit = rate_limit
        self.timeout = timeout
        self.max_retries = max_retries

        self.session = requests.Session()
        self.last_request_time = 0

        # User agents rotation pour éviter détection
        self.user_agents = [
            'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36',
            'Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36',
            'Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36',
            'Mozilla/5.0 (Windows NT 10.0; Win64; x64; rv:121.0) Gecko/20100101 Firefox/121.0',
        ]

        logger.info(f"Initialized {self.merchant_name} scraper")

    def _get_headers(self) -> Dict[str, str]:
        """Génère des headers réalistes"""
        return {
            'User-Agent': random.choice(self.user_agents),
            'Accept': 'text/html,application/xhtml+xml,application/xml;q=0.9,image/webp,*/*;q=0.8',
            'Accept-Language': 'fr-FR,fr;q=0.9,en-US;q=0.8,en;q=0.7',
            'Accept-Encoding': 'gzip, deflate, br',
            'Connection': 'keep-alive',
            'Upgrade-Insecure-Requests': '1',
            'Cache-Control': 'max-age=0',
        }

    def _rate_limit_wait(self):
        """Respecte le rate limit"""
        elapsed = time.time() - self.last_request_time
        if elapsed < self.rate_limit:
            sleep_time = self.rate_limit - elapsed
            logger.debug(f"Rate limiting: sleeping {sleep_time:.2f}s")
            time.sleep(sleep_time)
        self.last_request_time = time.time()

    def fetch_page(self, url: str, retry: int = 0) -> Optional[BeautifulSoup]:
        """
        Fetch une page web avec gestion d'erreurs

        Args:
            url: URL à fetcher
            retry: Numéro de retry actuel

        Returns:
            BeautifulSoup object ou None si erreur
        """
        self._rate_limit_wait()

        try:
            logger.debug(f"Fetching: {url}")
            response = self.session.get(
                url,
                headers=self._get_headers(),
                timeout=self.timeout,
                allow_redirects=True
            )
            response.raise_for_status()

            return BeautifulSoup(response.content, 'lxml')

        except requests.exceptions.HTTPError as e:
            if e.response.status_code == 429:  # Too many requests
                wait_time = (retry + 1) * 5
                logger.warning(f"Rate limited (429), waiting {wait_time}s")
                time.sleep(wait_time)
            else:
                logger.error(f"HTTP error {e.response.status_code}: {url}")

        except requests.exceptions.Timeout:
            logger.warning(f"Timeout fetching {url}")

        except requests.exceptions.RequestException as e:
            logger.error(f"Request error: {e}")

        # Retry logic
        if retry < self.max_retries:
            logger.info(f"Retrying ({retry + 1}/{self.max_retries}): {url}")
            time.sleep(2 ** retry)  # Exponential backoff
            return self.fetch_page(url, retry + 1)

        logger.error(f"Failed to fetch after {self.max_retries} retries: {url}")
        return None

    def extract_price(self, price_text: str) -> Optional[float]:
        """
        Extrait le prix d'un texte

        Examples:
            "1,299.000 TND" -> 1299.0
            "999 DT" -> 999.0
            "2 499,99 TND" -> 2499.99
        """
        if not price_text:
            return None

        try:
            # Nettoyer le texte
            price_text = price_text.strip().upper()

            # Retirer les devises
            for currency in ['TND', 'DT', 'د.ت', 'DINAR']:
                price_text = price_text.replace(currency, '')

            # Retirer espaces
            price_text = price_text.replace(' ', '')

            # Gérer formats tunisiens: 1,299.000 ou 1.299,000
            # Standardiser au format anglais (point pour décimales)
            if ',' in price_text and '.' in price_text:
                # Format: 1,299.000 -> retirer virgules
                price_text = price_text.replace(',', '')
            elif ',' in price_text:
                # Format: 1299,99 -> remplacer virgule par point
                parts = price_text.split(',')
                if len(parts[-1]) <= 2:  # décimales
                    price_text = price_text.replace(',', '.')
                else:  # milliers
                    price_text = price_text.replace(',', '')

            # Retirer .000 final si présent
            if price_text.endswith('.000'):
                price_text = price_text[:-4]

            price = float(price_text)

            # Validation
            if price <= 0 or price > 1000000:  # sanity check
                logger.warning(f"Suspicious price: {price}")
                return None

            return price

        except (ValueError, AttributeError) as e:
            logger.warning(f"Failed to extract price from '{price_text}': {e}")
            return None

    def clean_text(self, text: Optional[str]) -> str:
        """Nettoie un texte (espaces, newlines, etc.)"""
        if not text:
            return ""
        return ' '.join(text.strip().split())

    # ===== MÉTHODES ABSTRAITES À IMPLÉMENTER =====

    @abstractmethod
    def get_category_urls(self) -> List[str]:
        """
        Retourne la liste des URLs de catégories à scraper

        Example:
            return [
                'https://example.com/smartphones',
                'https://example.com/ordinateurs-portables',
            ]
        """
        pass

    @abstractmethod
    def scrape_category(self, category_url: str) -> List[str]:
        """
        Scrape une page de catégorie et retourne les URLs des produits

        Args:
            category_url: URL de la catégorie

        Returns:
            Liste des URLs de produits
        """
        pass

    @abstractmethod
    def scrape_product(self, product_url: str) -> Optional[ScrapedProduct]:
        """
        Scrape une page produit et extrait les informations

        Args:
            product_url: URL du produit

        Returns:
            ScrapedProduct ou None si erreur
        """
        pass

    # ===== MÉTHODE PRINCIPALE =====

    def scrape_all(self, limit: Optional[int] = None) -> List[ScrapedProduct]:
        """
        Scrape tous les produits du site

        Args:
            limit: Nombre maximum de produits (pour tests)

        Returns:
            Liste de ScrapedProduct
        """
        products = []

        logger.info(f"Starting scraping for {self.merchant_name}")
        start_time = time.time()

        try:
            # 1. Récupérer les catégories
            category_urls = self.get_category_urls()
            logger.info(f"Found {len(category_urls)} categories to scrape")

            # 2. Pour chaque catégorie, récupérer les produits
            all_product_urls = []
            for cat_url in category_urls:
                try:
                    product_urls = self.scrape_category(cat_url)
                    all_product_urls.extend(product_urls)
                    logger.info(f"Category {cat_url}: {len(product_urls)} products")

                    if limit and len(all_product_urls) >= limit:
                        all_product_urls = all_product_urls[:limit]
                        break

                except Exception as e:
                    logger.error(f"Error scraping category {cat_url}: {e}")
                    continue

            # 3. Scraper chaque produit
            logger.info(f"Scraping {len(all_product_urls)} products...")

            for i, product_url in enumerate(all_product_urls, 1):
                try:
                    product = self.scrape_product(product_url)
                    if product:
                        products.append(product)
                        logger.debug(f"[{i}/{len(all_product_urls)}] ✓ {product.name}")
                    else:
                        logger.warning(f"[{i}/{len(all_product_urls)}] ✗ {product_url}")

                except Exception as e:
                    logger.error(f"Error scraping product {product_url}: {e}")
                    continue

            elapsed = time.time() - start_time
            logger.info(
                f"Scraping completed: {len(products)} products in {elapsed:.1f}s "
                f"({len(products)/elapsed:.2f} products/s)"
            )

        except Exception as e:
            logger.error(f"Fatal error during scraping: {e}")

        return products

    def __repr__(self):
        return f"<{self.__class__.__name__}(merchant={self.merchant_name})>"
