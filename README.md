# Convertisseur Universel - Version Graphique

Une application de conversion d'unités avec une interface graphique moderne et intuitive, développée en Python avec CustomTkinter.

## 🚀 Fonctionnalités

- **Conversion d'unités** : Température, longueur, poids, temps, données
- **Interface intuitive** : Navigation facile entre les différentes catégories
- **Thème personnalisable** : Basculez entre les modes clair et sombre
- **Précision** : Résultats précis avec jusqu'à 4 décimales
- **Conversion bidirectionnelle** : Inversez facilement les unités source et cible
- **Multi-plateforme** : Fonctionne sur Windows, macOS et Linux

## 🛠️ Prérequis

- Python 3.13.7 (testé avec cette version, peut fonctionner avec des versions antérieures)
- pip (gestionnaire de paquets Python)
- Git (optionnel, uniquement nécessaire pour cloner le dépôt)
- Tkinter (généralement inclus avec Python)

## ⚙️ Installation

1. **Cloner le dépôt** :
   ```bash
   git clone https://github.com/votre-utilisateur/convertisseur_unites.git
   cd convertisseur_unites/interface_graphique
   ```

2. **Créer un environnement virtuel** (recommandé) :
   - Sur Windows :
     ```bash
     python -m venv venv
     .\venv\Scripts\activate
     ```
   - Sur macOS/Linux :
     ```bash
     python3 -m venv venv
     source venv/bin/activate
     ```

3. **Installer les dépendances** :
   ```bash
   pip install -r requirements.txt
   ```

   Détails des dépendances :
   - customtkinter==5.2.2 : Interface utilisateur moderne
   - pillow>=10.0.0 : Traitement d'images
   - tkintertable==1.3.3 : Tableaux interactifs
   - pint==0.25 : Gestion des unités et conversions

## 🚀 Lancement

1. Activez l'environnement virtuel si ce n'est pas déjà fait :
   - Windows : `.\venv\Scripts\activate`
   - macOS/Linux : `source venv/bin/activate`

2. Lancez l'application :
   - Méthode 1 : Exécutez le script Python directement
     ```bash
     python -m src.main
     ```
   - Méthode 2 : Utilisez le script de lancement
     - Sur Linux/macOS :
       ```bash
       chmod +x lanceur.sh
       ./lanceur.sh
       ```
     - Sur Windows :
       ```
       .\lanceur.bat
       ```
   ```bash
   python src/main.py
   ```

## 📝 Utilisation

1. Lancez l'application en suivant les instructions d'installation
2. Sélectionnez la catégorie de conversion (température, longueur, etc.)
3. Choisissez l'unité source dans la liste de gauche
4. Entrez la valeur à convertir
5. L'application affichera automatiquement le résultat dans l'unité cible
6. Utilisez le bouton d'échange (↔) pour inverser les unités source et cible

## 🔧 Dépannage

### Problèmes connus
- Si vous rencontrez des erreurs d'importation, assurez-vous que vous exécutez le script depuis le répertoire racine du projet
- En cas d'erreur liée à Tkinter, installez le paquet Tk pour votre distribution Linux :
  - Debian/Ubuntu : `sudo apt-get install python3-tk`
  - Fedora : `sudo dnf install python3-tkinter`
  - Arch Linux : `sudo pacman -S tk`

## 🤝 Contribution

Les contributions sont les bienvenues ! N'hésitez pas à ouvrir une issue ou une pull request.

## 📄 Licence

Ce projet est sous licence MIT. Voir le fichier `LICENSE` pour plus de détails.

## 🎨 Personnalisation

- **Changer de thème** : Utilisez l'interrupteur en bas du menu de gauche pour basculer entre les modes clair et sombre
- **Taille de fenêtre** : Redimensionnez la fenêtre selon vos préférences

## 🏗️ Structure du Projet

```
interface_graphique/
├── src/
│   ├── main.py                 # Point d'entrée de l'application
│   ├── gui/                    # Interface utilisateur
│   │   ├── __init__.py
│   │   ├── main_window.py      # Fenêtre principale
│   │   └── conversion_widget.py # Widget de conversion réutilisable
│   └── core/                   # Logique métier
│       ├── __init__.py
│       └── converters.py       # Moteur de conversion
├── assets/                    # Images, icônes, etc.
├── requirements.txt           # Dépendances Python
└── README.md                  # Ce fichier
```

## 🐛 Signaler un problème

Si vous rencontrez des problèmes ou avez des suggestions, veuillez [ouvrir une issue](https://github.com/votre-utilisateur/convertisseur_unites/issues).

## 🤝 Contribution

Les contributions sont les bienvenues ! N'hésitez pas à soumettre une Pull Request.

## 📜 Licence

Ce projet est sous licence MIT. Voir le fichier `LICENSE` pour plus de détails.

---

<div align="center">
  Développé avec ❤️ pour simplifier les conversions d'unités
</div>
