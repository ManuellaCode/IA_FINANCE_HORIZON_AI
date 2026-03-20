import pandas as pd

class SimulationMoteur:
    def __init__(self, revenu_mensuel, epargne_actuelle):
        """
        Initialise le profil financier du client.
        """
        self.revenu = revenu_mensuel
        self.epargne = epargne_actuelle

    def simuler_projet(self, df_processed, nom_projet, cout_projet, delai_mois):
        """
        Analyse le train de vie réel et répond sur la faisabilité[cite: 37, 54].
        """
        # 1. Calcul du train de vie réel (moyenne des dépenses) [cite: 37, 54]
        # On calcule la moyenne mensuelle des débits
        depenses_moyennes = abs(df_processed[df_processed['Montant'] < 0]['Montant'].sum() / 2) # Pour 2 mois de données
        
        # 2. Calcul du reste à vivre (Capacité d'épargne) [cite: 55]
        reste_a_vivre = self.revenu - depenses_moyennes
        
        # 3. Projection dans le futur [cite: 54]
        epargne_future = self.epargne + (reste_a_vivre * delai_mois)
        
        # 4. Résultat et conseils personnalisés [cite: 37, 55]
        if epargne_future >= cout_projet:
            return {
                "statut": "✅ RÉALISABLE",
                "message": f"Votre projet '{nom_projet}' est réaliste. Vous aurez assez d'épargne dans {delai_mois} mois."
            }
        else:
            deficit = cout_projet - epargne_future
            effort_mensuel = round(deficit / delai_mois, 2)
            # L'IA suggère des ajustements pour transformer le projet en réalité [cite: 37, 55]
            return {
                "statut": "⚠️ À AJUSTER",
                "message": f"Pour réaliser '{nom_projet}', l'IA suggère de réduire vos dépenses de {effort_mensuel}€ par mois."
            }

# --- Exemple de test pour ton projet ---
# simulateur = SimulationMoteur(revenu_mensuel=2500, epargne_actuelle=1500)
# rapport = simulateur.simuler_projet(df_processed, "Achat Voiture", 5000, 6)
# print(f"Résultat : {rapport['statut']}")
# print(f"Conseil : {rapport['message']}")