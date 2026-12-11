"""
Fonctions mathématiques utiles pour l'application
"""

# Détail : compter les vélos d'un type (champ propre à Vélib')
def compter_velos(types_de_velos, type_cherche: str) -> int:
    """Exemple : compter_velos([{"mechanical": 3}, {"ebike": 1}], "ebike") -> 1"""
    total = 0
    for element in types_de_velos or []:
        if isinstance(element, dict):
            total += element.get(type_cherche, 0)
    return total
