"""
Scrapers Package - Collection de scrapers pour sites tunisiens
"""

from .base_scraper import BaseScraper, ScrapedProduct
from .tunisianet_scraper import TunisianetScraper
from .mytek_scraper import MytekScraper

__all__ = [
    'BaseScraper',
    'ScrapedProduct',
    'TunisianetScraper',
    'MytekScraper',
]

# Registry de tous les scrapers disponibles
AVAILABLE_SCRAPERS = {
    'tunisianet': TunisianetScraper,
    'mytek': MytekScraper,
}


def get_scraper(merchant_name: str) -> BaseScraper:
    """
    Factory function pour obtenir un scraper

    Args:
        merchant_name: Nom du marchand (tunisianet, mytek, etc.)

    Returns:
        Instance du scraper

    Raises:
        ValueError: Si le marchand n'existe pas
    """
    merchant_name = merchant_name.lower()

    if merchant_name not in AVAILABLE_SCRAPERS:
        available = ', '.join(AVAILABLE_SCRAPERS.keys())
        raise ValueError(
            f"Unknown merchant '{merchant_name}'. "
            f"Available scrapers: {available}"
        )

    scraper_class = AVAILABLE_SCRAPERS[merchant_name]
    return scraper_class()


def list_scrapers() -> list:
    """Retourne la liste des scrapers disponibles"""
    return list(AVAILABLE_SCRAPERS.keys())
