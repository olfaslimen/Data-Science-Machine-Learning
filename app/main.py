from fastapi import FastAPI, HTTPException
from pydantic import ValidationError

# Initialisation de notre application Web FastAPI
app = FastAPI(
    title="API de Credit Scoring - ColabBank",
    description="API sécurisée permettant de valider les demandes et de calculer les risques de défaut.",
    version="1.0.0"
)

# On réutilise le schéma Pydantic défini précédemment : CreditApplicationSchema

@app.post("/predict-risk", tags=["Scoring"])
def predict_credit_risk(application: CreditApplicationSchema):
    """
    Endpoint d'évaluation du risque de crédit.
    Le validateur Pydantic intercepte automatiquement la requête avant qu'elle n'entre ici !
    """
    # Si les données arrivent ici, elles sont déjà GARANTIES valides grâce à Pydantic.
    data_dict = application.model_dump()
    
    # Simulation de la prédiction avec le modèle de Machine Learning entraîné
    # (Dans un vrai serveur, nous ferions : model.predict(df_formatted))
    valeur_credit = data_dict['credit_amount']
    duree = data_dict['duration']
    
    # Règle simulée pour l'exemple
    score_risque = "High Risk (Reject)" if (valeur_credit > 5000 and duree > 36) else "Low Risk (Accept)"
    
    return {
        "status": "success",
        "client_age": data_dict['age'],
        "evaluated_amount": valeur_credit,
        "credit_decision": score_risque,
        "reasoning": "Automated evaluation based on historical profiles."
    }

print("API FastAPI configurée avec succès !")
print("Pour la démarrer sur un serveur de production, vous utiliseriez la commande :")
print("  uvicorn main:app --host 0.0.0.0 --port 8000")
