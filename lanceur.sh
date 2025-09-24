#!/bin/bash
# Script de lancement pour Linux/macOS

# Vérifier si l'environnement virtuel existe
if [ ! -d "venv" ]; then
    echo "Création de l'environnement virtuel..."
    python3 -m venv venv
    source venv/bin/activate
    echo "Installation des dépendances..."
    pip install -r requirements.txt
else
    source venv/bin/activate
fi

echo "Lancement de l'application..."
python3 src/main.py

# Garder la fenêtre ouverte après l'exécution (uniquement si lancé en double-cliquant)
read -p "Appuyez sur une touche pour continuer..." -n1 -s
