from fastapi import FastAPI, HTTPException
import json

app = FastAPI(
    title="DSIA API",
    description="API FastAPI pour exposer un catalogue de produits informatiques",
    version="1.0.0"
)


# Chargement des données depuis data.json
with open("app/data.json", "r", encoding="utf-8") as file:
    data = json.load(file)

items = data["items"]


# Route d'accueil
@app.get("/")
def root():
    return {
        "message": "Bienvenue sur l'API DSIA",
        "version": "1.0.0"
    }


# Vérification de l'état de l'API
@app.get("/health")
def health():
    return {
        "status": "ok"
    }


# Récupérer tous les produits
@app.get("/items")
def get_items():
    return items


# Récupérer un produit par son identifiant
@app.get("/items/{item_id}")
def get_item(item_id: int):
    for item in items:
        if item["id"] == item_id:
            return item

    raise HTTPException(
        status_code=404,
        detail="Produit non trouvé"
    )