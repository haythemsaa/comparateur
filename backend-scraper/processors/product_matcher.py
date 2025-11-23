"""
Product Matcher - Déduplication et matching de produits
Identifie les produits identiques provenant de différents marchands
"""

from typing import List, Dict, Optional, Tuple
from dataclasses import dataclass
import re
from fuzzywuzzy import fuzz
from loguru import logger


@dataclass
class ProductMatch:
    """Résultat d'un matching de produit"""
    product_id: Optional[int]  # ID en DB si existe
    confidence: float  # Score de confiance (0-100)
    matched_by: str  # 'ean', 'name_exact', 'name_fuzzy'


class ProductMatcher:
    """
    Matching intelligent de produits

    Stratégie:
    1. Match par EAN (code barre) - 100% fiable
    2. Match par nom normalisé exact - très fiable
    3. Match par similarité fuzzy - moins fiable
    """

    # Seuils de matching
    EXACT_MATCH_THRESHOLD = 100
    FUZZY_MATCH_THRESHOLD = 85
    MIN_CONFIDENCE = 70

    def __init__(self, db_connection=None):
        """
        Args:
            db_connection: Connexion à la base de données (optionnel)
        """
        self.db = db_connection

    def normalize_name(self, name: str) -> str:
        """
        Normalise un nom de produit pour comparaison

        Transformations:
        - Lowercase
        - Retirer ponctuation
        - Retirer mots-clés marketing
        - Standardiser espaces
        - Normaliser unités (Go/GB, To/TB, etc.)

        Examples:
            "Apple iPhone 15 Pro Max 256Go - Titane Bleu"
            -> "apple iphone 15 pro max 256gb titane bleu"
        """
        if not name:
            return ""

        # Lowercase
        name = name.lower()

        # Retirer ponctuation sauf chiffres et lettres
        name = re.sub(r'[^\w\s]', ' ', name)

        # Normaliser unités de stockage
        name = re.sub(r'\b(\d+)\s*go\b', r'\1gb', name)
        name = re.sub(r'\b(\d+)\s*to\b', r'\1tb', name)
        name = re.sub(r'\b(\d+)\s*mo\b', r'\1mb', name)

        # Normaliser RAM
        name = re.sub(r'\b(\d+)\s*g(?:b)?\s+ram\b', r'\1gb', name)

        # Retirer mots marketing
        marketing_words = [
            'nouveau', 'new', 'original', 'officiel', 'garantie',
            'livraison', 'gratuite', 'promo', 'offre', 'special',
            'tunisie', 'tunisia'
        ]
        for word in marketing_words:
            name = re.sub(rf'\b{word}\b', '', name)

        # Standardiser espaces
        name = ' '.join(name.split())

        return name.strip()

    def extract_model_identifiers(self, name: str) -> Dict[str, str]:
        """
        Extrait les identifiants clés d'un produit

        Returns:
            {
                'brand': 'apple',
                'model': 'iphone 15 pro',
                'capacity': '256gb',
                'color': 'blue'
            }
        """
        identifiers = {}
        normalized = self.normalize_name(name)

        # Marques courantes
        brands = [
            'apple', 'samsung', 'xiaomi', 'oppo', 'huawei',
            'dell', 'hp', 'lenovo', 'asus', 'acer', 'msi',
            'sony', 'lg', 'bose', 'jbl'
        ]
        for brand in brands:
            if brand in normalized:
                identifiers['brand'] = brand
                break

        # Capacité de stockage
        capacity_match = re.search(r'(\d+(?:gb|tb|mb))', normalized)
        if capacity_match:
            identifiers['capacity'] = capacity_match.group(1)

        # Modèle (simplifié - à améliorer selon besoins)
        # Ex: "iphone 15 pro max" -> modèle: "iphone 15 pro max"
        model_patterns = [
            r'(iphone\s+\d+\s+pro\s+max)',
            r'(iphone\s+\d+\s+pro)',
            r'(iphone\s+\d+)',
            r'(galaxy\s+s\d+\s+ultra)',
            r'(galaxy\s+s\d+)',
            r'(xps\s+\d+)',
            r'(macbook\s+(?:pro|air)\s+\d+)',
        ]
        for pattern in model_patterns:
            match = re.search(pattern, normalized)
            if match:
                identifiers['model'] = match.group(1)
                break

        return identifiers

    def match_by_ean(self, ean: str) -> Optional[int]:
        """
        Match par code EAN (barcode)
        Le plus fiable - match exact

        Args:
            ean: Code EAN du produit

        Returns:
            product_id si trouvé, None sinon
        """
        if not ean or not self.db:
            return None

        # Query DB (pseudo-code, adapter selon votre ORM)
        # result = self.db.query("SELECT id FROM products WHERE ean = ?", ean)
        # return result['id'] if result else None

        # Pour le moment, retourner None (implémentation DB à venir)
        return None

    def match_by_name(
        self,
        name: str,
        threshold: int = FUZZY_MATCH_THRESHOLD
    ) -> Optional[ProductMatch]:
        """
        Match par nom de produit

        Processus:
        1. Normaliser le nom
        2. Chercher match exact en DB
        3. Si pas de match exact, fuzzy matching
        4. Retourner meilleur match si > threshold

        Args:
            name: Nom du produit
            threshold: Seuil minimum de similarité

        Returns:
            ProductMatch ou None
        """
        normalized = self.normalize_name(name)

        if not self.db:
            # Mode sans DB - juste pour tests
            return ProductMatch(
                product_id=None,
                confidence=0,
                matched_by='no_db'
            )

        # 1. Chercher match exact
        # exact_match = self.db.query(
        #     "SELECT id FROM products WHERE normalized_name = ?",
        #     normalized
        # )
        # if exact_match:
        #     return ProductMatch(
        #         product_id=exact_match['id'],
        #         confidence=100.0,
        #         matched_by='name_exact'
        #     )

        # 2. Fuzzy matching
        # products = self.db.query("SELECT id, name FROM products LIMIT 1000")
        # best_match = None
        # best_score = 0
        #
        # for product in products:
        #     score = fuzz.ratio(normalized, self.normalize_name(product['name']))
        #     if score > best_score:
        #         best_score = score
        #         best_match = product
        #
        # if best_score >= threshold:
        #     return ProductMatch(
        #         product_id=best_match['id'],
        #         confidence=best_score,
        #         matched_by='name_fuzzy'
        #     )

        return None

    def find_match(
        self,
        name: str,
        ean: Optional[str] = None
    ) -> ProductMatch:
        """
        Trouve le meilleur match pour un produit

        Args:
            name: Nom du produit
            ean: Code EAN (optionnel)

        Returns:
            ProductMatch avec le meilleur résultat
        """
        # 1. Essayer match par EAN (le plus fiable)
        if ean:
            product_id = self.match_by_ean(ean)
            if product_id:
                logger.debug(f"Match by EAN: {ean} -> product_id={product_id}")
                return ProductMatch(
                    product_id=product_id,
                    confidence=100.0,
                    matched_by='ean'
                )

        # 2. Essayer match par nom
        name_match = self.match_by_name(name)
        if name_match:
            logger.debug(
                f"Match by name: '{name}' -> "
                f"product_id={name_match.product_id} "
                f"(confidence={name_match.confidence:.1f}%)"
            )
            return name_match

        # 3. Aucun match - nouveau produit
        logger.debug(f"No match found for: {name}")
        return ProductMatch(
            product_id=None,
            confidence=0.0,
            matched_by='none'
        )

    def are_same_product(self, name1: str, name2: str) -> Tuple[bool, float]:
        """
        Compare deux noms de produits

        Args:
            name1: Premier nom
            name2: Deuxième nom

        Returns:
            (is_same, confidence_score)
        """
        norm1 = self.normalize_name(name1)
        norm2 = self.normalize_name(name2)

        # Match exact
        if norm1 == norm2:
            return True, 100.0

        # Fuzzy match
        score = fuzz.ratio(norm1, norm2)

        is_same = score >= self.FUZZY_MATCH_THRESHOLD
        return is_same, score


# === TESTS ===
if __name__ == "__main__":
    matcher = ProductMatcher()

    # Test normalisation
    tests = [
        "Apple iPhone 15 Pro Max 256Go - Titane Bleu",
        "iPhone 15 Pro Max 256GB Titanium Blue",
        "IPHONE 15 PRO MAX, 256 GO, BLEU TITANE (NOUVEAU)",
    ]

    print("=== Test Normalisation ===")
    for name in tests:
        normalized = matcher.normalize_name(name)
        print(f"Original:    {name}")
        print(f"Normalized:  {normalized}")
        print()

    # Test similarité
    print("\n=== Test Similarité ===")
    name1 = "Samsung Galaxy S24 Ultra 256GB"
    name2 = "Galaxy S24 Ultra 256Go Noir"
    name3 = "iPhone 15 Pro 128GB"

    same12, score12 = matcher.are_same_product(name1, name2)
    same13, score13 = matcher.are_same_product(name1, name3)

    print(f"'{name1}' vs '{name2}'")
    print(f"  Same: {same12}, Score: {score12:.1f}%\n")

    print(f"'{name1}' vs '{name3}'")
    print(f"  Same: {same13}, Score: {score13:.1f}%\n")
