from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field, field_validator

# 1. Définition du schéma de validation (Pydantic)
ALLOWED_CHECKING = ('<0', '0<=X<200', 'no checking', '>=200')
ALLOWED_PURPOSES = ('radio/tv', 'education', 'furniture/equipment', 'new car', 'used car', 'business', 'domestic appliance', 'repairs', 'other', 'retraining')

class CreditApplicationSchema(BaseModel):
    age: int = Field(..., ge=18, le=100, description="L'âge du demandeur (majeur uniquement)")
    credit_amount: float = Field(..., gt=0, description="Le montant du crédit doit être strictement positif")
    duration: int = Field(..., gt=0, le=120, description="La durée du crédit en mois (entre 1 et 120)")
    checking_status: str
    purpose: str

    @field_validator('checking_status')
    @classmethod
    def validate_checking_status(cls, value: str) -> str:
        if value not in ALLOWED_CHECKING:
            raise ValueError(f"Statut de compte '{value}' invalide. Doit être parmi : {ALLOWED_CHECKING}")
        return value

    @field_validator('purpose')
    @classmethod
    def validate_purpose(cls, value: str) -> str:
        if value not in ALLOWED_PURPOSES:
            raise ValueError(f"But du crédit '{value}' invalide. Doit être parmi : {ALLOWED_PURPOSES}")
        return value

# 2. Initialisation de l'API FastAPI
app = FastAPI(
    title="API de Credit Scoring - ColabBank",
    description="API sécurisée permettant de valider les demandes et de calculer les risques de défaut.",
    version="1.0.0"
)

@app.post("/predict-risk", tags=["Scoring"])
def predict_credit_risk(application: CreditApplicationSchema):
    """
    Endpoint d'évaluation du risque de crédit.
    Le validateur Pydantic intercepte automatiquement la requête avant qu'elle n'entre ici !
    """
    data_dict = application.model_dump()
    
    valeur_credit = data_dict['credit_amount']
    duree = data_dict['duration']

    # Règle décisionnelle simulée pour l'API
    score_risque = "High Risk (Reject)" if (valeur_credit > 5000 and duree > 36) else "Low Risk (Accept)"

    return {
        "status": "success",
        "client_age": data_dict['age'],
        "evaluated_amount": valeur_credit,
        "credit_decision": score_risque,
        "reasoning": "Automated evaluation based on historical profiles."
    }