from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

# Initialisation de l'application FastAPI
app = FastAPI()

# Configuration du CORS (Cross-Origin Resource Sharing)
# Ceci est nécessaire pour permettre à votre frontend (port 3001) 
# de communiquer avec votre backend (port 8000)
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # Autorise toutes les origines (pour le développement)
    allow_methods=["*"],  # Autorise toutes les méthodes (GET, POST, etc.)
    allow_headers=["*"],  # Autorise tous les en-têtes
)

# Route principale de l'API
@app.get("/")
def read_root():
    return {
        "status": "success", 
        "message": "Bienvenue sur l'API du Hackathon", 
        "service": "Backend opérationnel"
    }

# Vous pouvez ajouter vos futures routes ici
@app.get("/items")
def read_items():
    return {"items": ["Sécurité", "IA", "Monitoring"]}