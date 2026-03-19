import pandas as pd
import random
from datetime import datetime, timedelta
import matplotlib.pyplot as plt

# --- 1. GÉNÉRATION DES DONNÉES ---
def generate_mock_data():
    categories = {
        "Loyer": ["Loyer Mars", "Loyer Avril"],
        "Alimentation": ["Monoprix", "Carrefour", "Lidl"],
        "Loisirs": ["Netflix", "Spotify", "Cinema Gaumont"],
        "Projet_Emménagement": ["IKEA", "Leroy Merlin", "Frais de Notaire", "Darty"]
    }
    
    data = []
    start_date = datetime(2024, 1, 1)
    
    for i in range(60): 
        date = start_date + timedelta(days=i)
        if 20 <= i <= 30: # Simulation du pic de dépenses d'emménagement
            label = random.choice(categories["Projet_Emménagement"])
            amount = random.uniform(-800, -50)
        else:
            cat = random.choice(["Loyer", "Alimentation", "Loisirs"])
            label = random.choice(categories[cat])
            amount = random.uniform(-100, -10) # Dépenses quotidiennes plus réalistes
            
        data.append([date.strftime("%Y-%m-%d"), label, round(amount, 2)])
    
    return pd.DataFrame(data, columns=["Date", "Libellé", "Montant"])

# --- 2. PRÉPARATION DES DONNÉES ---
def preprocess_transactions(df):
    df['Date'] = pd.to_datetime(df['Date'])
    df['Libellé_Clean'] = df['Libellé'].str.lower()
    return df

# --- 3. LOGIQUE IA : DÉTECTION ---
def detect_life_moments(df):
    keywords = {
        "EMMÉNAGEMENT": ["ikea", "leroy merlin", "notaire", "darty"],
        "VOYAGE": ["air france", "booking", "sncf"]
    }
    detected = []
    for moment, tokens in keywords.items():
        if len(df[df['Libellé_Clean'].str.contains('|'.join(tokens))]) >= 3:
            detected.append(moment)
    return detected

# --- 4. LOGIQUE IA : SIMULATION ---
def simuler_projet(df, revenu, epargne, cout_projet, mois):
    # Calcul de la dépense moyenne mensuelle réelle (sur 2 mois ici)
    depenses_totales = abs(df['Montant'].sum())
    depenses_mensuelles_moy = depenses_totales / 2 
    
    # Marge de sécurité de 10%
    reste_a_vivre = revenu - (depenses_mensuelles_moy * 1.1)
    total_futur = epargne + (reste_a_vivre * mois)
    
    if total_futur >= cout_projet:
        return "PROJET RÉALISABLE ✅"
    else:
        effort = round((cout_projet - total_futur) / mois, 2)
        return f"PROJET RISQUÉ ⚠️ (Manque {effort}€/mois)"

# --- 5. LOGIQUE IA : ALERTE DÉCOUVERT (La fonction manquante) ---
def anticiper_decouvert(df, solde_actuel):
    # Calcul du rythme de dépense quotidien sur les 7 derniers jours
    derniers_jours = df.tail(7)
    rythme_quotidien = abs(derniers_jours['Montant'].sum()) / 7
    
    # Prédiction à 10 jours
    projection = solde_actuel - (rythme_quotidien * 10)
    
    if projection < 0:
        return {
            "alerte": True,
            "message": f"⚠️ ALERTE : Risque de découvert estimé à {round(projection, 2)}€ d'ici 10 jours.",
            "conseil": "Réduisez vos dépenses 'Loisirs' cette semaine."
        }
    else:
        return {
            "alerte": False,
            "message": "✅ Solde sain : Aucune alerte de découvert à l'horizon.",
            "conseil": "Vous pouvez maintenir votre rythme actuel."
        }

# --- 6. FONCTION DE DÉMONSTRATION ---
def demontrer_fiabilite(evenements, verdict):
    print("\n" + "="*40)
    print("      DÉMONSTRATION HORIZON IA")
    print("="*40)
    print(f"Capacité d'analyse : OK")
    print(f"Moments détectés   : {', '.join(evenements) if evenements else 'Aucun'}")
    print(f"Sécurité appliquée : OUI (Marge 10%)")
    print(f"Verdict Final      : {verdict}")
    print("="*40)




def generer_graphique_projection(epargne_initiale, revenu, depenses_mensuelles, cout_projet, mois):
    # Calcul de l'évolution mois par mois
    epargne_mensuelle = revenu - (depenses_mensuelles * 1.1) # Avec marge de sécurité
    mois_series = list(range(mois + 1))
    evolution_epargne = [epargne_initiale + (epargne_mensuelle * m) for m in mois_series]
    
    # Création du graphique
    plt.figure(figsize=(10, 6))
    plt.plot(mois_series, evolution_epargne, marker='o', linestyle='-', color='b', label='Projection Épargne')
    plt.axhline(y=cout_projet, color='r', linestyle='--', label='Objectif Projet')
    
    # Personnalisation
    plt.title("Projection Financière Horizon IA", fontsize=14)
    plt.xlabel("Mois")
    plt.ylabel("Montant (€)")
    plt.grid(True, linestyle=':', alpha=0.6)
    plt.legend()
    
    # Affichage
    print("\n📊 Génération du graphique de projection en cours...")
    plt.show()

# --- EXÉCUTION DU SCRIPT ---
if __name__ == "__main__":
    df_raw = generate_mock_data()
    df_processed = preprocess_transactions(df_raw)
    
    print("--- APERÇU DES TRANSACTIONS ---")
    print(df_processed.head(5))

    # Brique 1 : Détection
    moments = detect_life_moments(df_processed)

    # Brique 2 : Simulation (Revenu 2800€, Epargne 2000€)
    verdict = simuler_projet(df_processed, revenu=2800, epargne=2000, cout_projet=5000, mois=6)

    # Brique 3 : Alerte (Solde actuel de 400€)
    check_decouvert = anticiper_decouvert(df_processed, solde_actuel=400)


    
    # Brique 4 : Visualisation Graphique
    depenses_moy = abs(df_processed['Montant'].sum()) / 2
    generer_graphique_projection(
        epargne_initiale=2000, 
        revenu=2800, 
        depenses_mensuelles=depenses_moy, 
        cout_projet=5000, 
        mois=6
    )

    # Affichage final
    demontrer_fiabilite(moments, verdict)
    
    print("\n--- SYSTÈME D'ALERTE PRÉDICTIF ---")
    print(check_decouvert['message'])
    print(f"💡 Conseil : {check_decouvert['conseil']}")
