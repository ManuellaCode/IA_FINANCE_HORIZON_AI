import numpy as np

# Ajoute cette méthode à ta classe SimulationMoteur dans simulation.py
def calculer_marge_securite(self, df_processed):
    """
    Calcule une marge de sécurité basée sur la volatilité des dépenses.
    Plus les dépenses varient, plus la marge est haute.
    """
    # On regarde l'écart-type des dépenses mensuelles
    # Pour cet exemple simple, on simule une mesure de risque
    volatilite = df_processed['Montant'].std()
    
    # On définit une marge entre 5% et 15% du budget
    if volatilite > 500:
        return 0.15 # 15% de sécurité si les dépenses sont instables
    else:
        return 0.05 # 5% si le client est très régulier

def simuler_projet_securise(self, df_processed, nom_projet, cout_projet, delai_mois):
    # 1. Calcul de base
    depenses_moyennes = abs(df_processed[df_processed['Montant'] < 0]['Montant'].sum() / 2)
    
    # 2. Application de la marge de sécurité IA
    marge = self.calculer_marge_securite(df_processed)
    depenses_avec_securite = depenses_moyennes * (1 + marge)
    
    # 3. Nouvelle projection
    reste_a_vivre_reel = self.revenu - depenses_avec_securite
    epargne_future = self.epargne + (reste_a_vivre_reel * delai_mois)
    
    if epargne_future >= cout_projet:
        return f"✅ Projet sûr. L'IA a inclus une marge de sécurité de {int(marge*100)}% pour vos imprévus."
    else:
        effort = round((cout_projet - epargne_future) / delai_mois, 2)
        return f"⚠️ Attention : avec une marge de sécurité pour imprévus, il vous manque {effort}€/mois."