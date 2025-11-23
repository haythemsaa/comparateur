#!/usr/bin/env python
"""
Script pour lancer le scraping manuellement

Usage:
    python scripts/run_scraper.py --merchant tunisianet --limit 50
    python scripts/run_scraper.py --all --limit 100
"""

import sys
import argparse
from pathlib import Path

# Ajouter le dossier parent au path
sys.path.insert(0, str(Path(__file__).parent.parent))

from scrapers import get_scraper, list_scrapers
from loguru import logger
import json


def main():
    parser = argparse.ArgumentParser(description='Lancer le scraping manuellement')

    parser.add_argument(
        '--merchant',
        type=str,
        help='Nom du marchand à scraper (tunisianet, mytek, etc.)'
    )

    parser.add_argument(
        '--all',
        action='store_true',
        help='Scraper tous les marchands'
    )

    parser.add_argument(
        '--limit',
        type=int,
        default=None,
        help='Limite de produits à scraper (pour tests)'
    )

    parser.add_argument(
        '--output',
        type=str,
        default=None,
        help='Fichier JSON de sortie (optionnel)'
    )

    parser.add_argument(
        '--verbose',
        action='store_true',
        help='Mode verbose (plus de logs)'
    )

    args = parser.parse_args()

    # Configuration logs
    log_level = "DEBUG" if args.verbose else "INFO"
    logger.remove()
    logger.add(sys.stdout, level=log_level)
    logger.add("logs/scraper_{time}.log", rotation="1 day", level="DEBUG")

    # Validation
    if not args.merchant and not args.all:
        parser.error("Vous devez spécifier --merchant ou --all")

    if args.merchant and args.all:
        parser.error("Impossible d'utiliser --merchant et --all ensemble")

    # Déterminer les marchands à scraper
    if args.all:
        merchants = list_scrapers()
        logger.info(f"Scraping de tous les marchands: {', '.join(merchants)}")
    else:
        merchants = [args.merchant]
        logger.info(f"Scraping du marchand: {args.merchant}")

    # Scraping
    all_products = []

    for merchant_name in merchants:
        try:
            logger.info(f"\n{'='*60}")
            logger.info(f"Démarrage scraping: {merchant_name}")
            logger.info(f"{'='*60}\n")

            scraper = get_scraper(merchant_name)
            products = scraper.scrape_all(limit=args.limit)

            logger.info(f"\n✅ {merchant_name}: {len(products)} produits scrapés\n")

            # Convertir en dict pour JSON
            products_dict = [
                {
                    'name': p.name,
                    'price': float(p.price),
                    'url': p.url,
                    'merchant': p.merchant,
                    'original_price': float(p.original_price) if p.original_price else None,
                    'image_url': p.image_url,
                    'availability': p.availability,
                    'category': p.category,
                    'brand': p.brand,
                }
                for p in products
            ]

            all_products.extend(products_dict)

        except Exception as e:
            logger.error(f"❌ Erreur lors du scraping de {merchant_name}: {e}")
            continue

    # Résumé final
    logger.info(f"\n{'='*60}")
    logger.info(f"RÉSUMÉ FINAL")
    logger.info(f"{'='*60}")
    logger.info(f"Total produits scrapés: {len(all_products)}")
    logger.info(f"Marchands: {', '.join(merchants)}")

    # Statistiques par marchand
    merchant_counts = {}
    for p in all_products:
        merchant = p['merchant']
        merchant_counts[merchant] = merchant_counts.get(merchant, 0) + 1

    for merchant, count in merchant_counts.items():
        logger.info(f"  - {merchant}: {count} produits")

    # Sauvegarder en JSON si demandé
    if args.output:
        output_path = Path(args.output)
        output_path.parent.mkdir(parents=True, exist_ok=True)

        with open(output_path, 'w', encoding='utf-8') as f:
            json.dump(all_products, f, ensure_ascii=False, indent=2)

        logger.info(f"\n💾 Résultats sauvegardés dans: {output_path}")

    # Afficher quelques exemples
    if all_products:
        logger.info(f"\n📋 Exemples de produits scrapés:")
        for i, product in enumerate(all_products[:5], 1):
            logger.info(f"\n{i}. {product['name']}")
            logger.info(f"   Prix: {product['price']} TND")
            logger.info(f"   Marchand: {product['merchant']}")
            logger.info(f"   URL: {product['url'][:80]}...")

    logger.info(f"\n✅ Scraping terminé!")


if __name__ == '__main__':
    main()
