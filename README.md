# Convertisseur Universel en C

Un outil complet de conversion et de calcul développé en langage C, offrant diverses fonctionnalités de conversion d'unités et de calculs temporels.

## Fonctionnalités

### 1. 🚀 Conversions d'Unités
- **Température** : Celsius, Fahrenheit, Kelvin
- **Poids** : Kilogrammes, Livres, Grammes, Onces
- **Longueur** : Mètres, Pieds, Kilomètres, Miles

### 2. ⚡ Opérations sur les Bits
- ET logique (&)
- OU logique (|)
- OU exclusif (^)
- Décalages gauche (<<) et droite (>>)

### 3. ⏱️ Calculatrice de Temps Avancée
- Conversion entre unités de temps (secondes, minutes, heures, jours, semaines)
- Calcul de durée entre deux dates
- Ajout/soustraction de temps à la date actuelle
- Calcul d'âge à partir d'une date de naissance
- **Nouveau** : Addition de plusieurs durées avec affichage dans différentes unités

## 🛠️ Installation

### Prérequis
- Un compilateur C (gcc recommandé)
- Système d'exploitation : Windows, Linux ou macOS

### Compilation
```bash
gcc convertisseur_unites.c -o convertisseur_unites
```

### Exécution
```bash
# Sur Windows
.\convertisseur_unites.exe

# Sur Linux/macOS
./convertisseur_unites
```

## 📝 Utilisation

Le programme présente un menu interactif avec des options numérotées. Suivez simplement les instructions à l'écran.

### Exemple : Addition de durées
```
=== CALCULATRICE DE TEMPS ===
...
5. Additionner plusieurs durees
...

Duree #1 (ou 0 0 0 0 pour terminer) : 0 2 30 0
Duree #2 (ou 0 0 0 0 pour terminer) : 1 1 15 30
Duree #3 (ou 0 0 0 0 pour terminer) : 0 0 0 0

=== RESULTAT DE L'ADDITION ===
Duree totale : 1 jours, 3 heures, 45 minutes, 30 secondes

Equivalences :
- Secondes : 99930 s
- Minutes  : 1665.50 min
- Heures   : 27.76 h
- Jours    : 1.16 j
- Semaines : 0.17 sem
```

## 📋 Format des Entrées
- **Dates** : `JJ MM AAAA` (ex: `19 09 2023`)
- **Durées** : `JJ HH MM SS` (ex: `0 2 30 0` pour 2h30)
- **Températures** : Nombres décimaux (ex: `25.5`)

## 🐛 Signaler un Problème
Si vous rencontrez un bug ou souhaitez suggérer une amélioration, veuillez ouvrir une [issue](https://github.com/votre-utilisateur/convertisseur-universel/issues).

## 📜 Licence
Ce projet est sous licence MIT. Voir le fichier `LICENSE` pour plus de détails.

## 🙏 Remerciements
- Développé avec ❤️ pour faciliter les conversions quotidiennes
- Merci à la communauté C pour son soutien

---

<p align="center">
  <img src="https://img.shields.io/badge/Made%20with-C-1f425f.svg" alt="Made with C">
  <img src="https://img.shields.io/badge/license-MIT-blue.svg" alt="License: MIT">
  <img src="https://img.shields.io/badge/version-1.0.0-green.svg" alt="Version: 1.0.0">
</p>
