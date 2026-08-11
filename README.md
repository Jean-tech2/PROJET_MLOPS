# DSIA APi

API REST développée avec FastAPI dans le cadre du projet MLOps du Master 1 DSIA.

## 1. Description du projet

Ce projet consiste à développer une API REST avec FastAPI permettant d'exposer des données provenant d'un fichier JSON.

Le thème choisi pour les données est un **catalogue de produits informatiques**.

L'API permet de consulter les produits disponibles, de vérifier l'état du service et de rechercher un produit à partir de son identifiant.

Le projet a également pour objectif de conteneuriser l'API avec Docker et de publier l'image Docker sur Docker Hub.

---

## 2. Technologies utilisées

- Python 3.11
- FastAPI
- Uvicorn
- Docker
- Docker Hub
- JSON

---

## 3. Structure du projet

```text
PROJET_MLOPS/
│
├── app/
│   ├── main.py
│   └── data.json
│
├── .dockerignore
├── Dockerfile
├── requirements.txt
└── README.md

## 4. Données

Le fichier app/data.json constitue la source unique des données de l'API. Il contient 12 produits informatiques. Chaque produit possède les informations suivantes :
id : identifiant unique du produit
nom : nom du produit
categorie : catégorie du produit
prix : prix du produit
stock : quantité disponible en stock

## 5. Routes de l'API
- GET /
Retourne un message de bienvenue et la version de l'API.
- GET /health
Permet de vérifier que l'API fonctionne correctement.
- GET /items
Retourne tous les produits présents dans le fichier data.json.
- GET /items/{item_id}
Retourne un produit à partir de son identifiant.

## 6. Installation en local
*Prérequis*
Python 3.11
Docker Desktop
Git

Création de l'environnement virtuel
Sous Windows : python -m venv .venv
Activation : .\.venv\Scripts\Activate.ps1
Installation des dépendances : python -m pip install -r requirements.txt
Lancement de l'API : uvicorn app.main:app --reload
L'API est accessible à : http://127.0.0.1:8000
La documentation interactive Swagger est disponible à : http://127.0.0.1:8000/docs

## 7. Utilisation avec Docker
Construction de l'image : docker build -t dsia-api:latest .
Lancement du conteneur : docker run -d -p 8000:8000 --name dsia-api-container dsia-api:latest
Vérification du conteneur : docker ps
L'API est accessible à : http://127.0.0.1:8000
La documentation interactive Swagger est disponible à : http://127.0.0.1:8000/docs

## 8. Docker Hub
Repository : jeyyypii/dsia-api
Version publiée : jeyyypii/dsia-api:v1.0
Télécharger l'image : docker pull jeyyypii/dsia-api:v1.0
Lancer l'image depuis Docker Hub : Lancer l'image depuis Docker Hub

## 9. Membres du projet
Jean Philippe Diaz