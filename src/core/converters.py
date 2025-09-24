from enum import Enum
from typing import Dict, List, Tuple, Union

class UnitCategory(Enum):
    TEMPERATURE = "température"
    LENGTH = "longueur"
    WEIGHT = "poids"
    TIME = "temps"
    DATA = "données"

class UnitConverter:
    """Classe de base pour les convertisseurs d'unités"""
    
    def __init__(self):
        self.conversions: Dict[str, Dict[str, float]] = {}
        self.categories: Dict[str, UnitCategory] = {}
    
    def add_conversion(self, from_unit: str, to_unit: str, factor: float, category: UnitCategory):
        """Ajoute une conversion entre deux unités"""
        if from_unit not in self.conversions:
            self.conversions[from_unit] = {}
            self.categories[from_unit] = category
        self.conversions[from_unit][to_unit] = factor
    
    def convert(self, value: float, from_unit: str, to_unit: str) -> float:
        """Convertit une valeur d'une unité à une autre"""
        if from_unit == to_unit:
            return value
            
        # Vérifier si la conversion directe existe
        if from_unit in self.conversions and to_unit in self.conversions[from_unit]:
            return value * self.conversions[from_unit][to_unit]
            
        # Essayer la conversion inverse
        if to_unit in self.conversions and from_unit in self.conversions[to_unit]:
            return value / self.conversions[to_unit][from_unit]
            
        # Si aucune conversion directe n'existe, essayer une conversion via une unité intermédiaire
        for unit in self.conversions:
            if (from_unit in self.conversions[unit] and 
                to_unit in self.conversions[unit]):
                return (value * self.conversions[unit][from_unit] * 
                        self.conversions[unit][to_unit])
        
        raise ValueError(f"Conversion non supportée de {from_unit} à {to_unit}")
    
    def get_units_by_category(self, category: UnitCategory) -> List[str]:
        """Retourne toutes les unités d'une catégorie donnée"""
        return [unit for unit, cat in self.categories.items() if cat == category]

# Création d'une instance globale du convertisseur
converter = UnitConverter()

def init_converters():
    """Initialise les convertisseurs avec les unités de base"""
    # Température
    converter.add_conversion("celsius", "fahrenheit", 9/5, UnitCategory.TEMPERATURE)
    converter.add_conversion("celsius", "kelvin", 1, UnitCategory.TEMPERATURE)
    converter.add_conversion("fahrenheit", "kelvin", 5/9, UnitCategory.TEMPERATURE)
    
    # Longueur
    converter.add_conversion("mètre", "kilomètre", 0.001, UnitCategory.LENGTH)
    converter.add_conversion("mètre", "centimètre", 100, UnitCategory.LENGTH)
    converter.add_conversion("mètre", "millimètre", 1000, UnitCategory.LENGTH)
    converter.add_conversion("mètre", "pied", 3.28084, UnitCategory.LENGTH)
    converter.add_conversion("mètre", "pouce", 39.3701, UnitCategory.LENGTH)
    converter.add_conversion("mètre", "mile", 0.000621371, UnitCategory.LENGTH)
    
    # Poids
    converter.add_conversion("kilogramme", "gramme", 1000, UnitCategory.WEIGHT)
    converter.add_conversion("kilogramme", "milligramme", 1e6, UnitCategory.WEIGHT)
    converter.add_conversion("kilogramme", "livre", 2.20462, UnitCategory.WEIGHT)
    converter.add_conversion("kilogramme", "once", 35.274, UnitCategory.WEIGHT)
    converter.add_conversion("kilogramme", "tonne", 0.001, UnitCategory.WEIGHT)
    
    # Temps
    converter.add_conversion("seconde", "minute", 1/60, UnitCategory.TIME)
    converter.add_conversion("seconde", "heure", 1/3600, UnitCategory.TIME)
    converter.add_conversion("seconde", "jour", 1/86400, UnitCategory.TIME)
    converter.add_conversion("seconde", "semaine", 1/604800, UnitCategory.TIME)
    converter.add_conversion("seconde", "mois", 1/2.628e6, UnitCategory.TIME)
    converter.add_conversion("seconde", "année", 1/3.154e7, UnitCategory.TIME)
    
    # Données
    converter.add_conversion("octet", "kilooctet", 1/1024, UnitCategory.DATA)
    converter.add_conversion("octet", "mégaoctet", 1/(1024**2), UnitCategory.DATA)
    converter.add_conversion("octet", "gigaoctet", 1/(1024**3), UnitCategory.DATA)
    converter.add_conversion("octet", "téraoctet", 1/(1024**4), UnitCategory.DATA)
    converter.add_conversion("octet", "bit", 8, UnitCategory.DATA)

# Initialisation des convertisseurs au chargement du module
init_converters()
