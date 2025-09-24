#include <stdio.h>
#include <stdlib.h>
#include <math.h>
#include <time.h>
#include <stdbool.h>

// Fonctions de conversion de température
void convertirTemperature() {
    int choix;
    double valeur, resultat;
    
    printf("\n=== CONVERSION DE TEMPERATURE ===\n");
    printf("1. Celsius vers Fahrenheit\n");
    printf("2. Fahrenheit vers Celsius\n");
    printf("3. Celsius vers Kelvin\n");
    printf("4. Kelvin vers Celsius\n");
    printf("Choisissez une option (1-4): ");
    scanf("%d", &choix);
    
    printf("Entrez la valeur a convertir: ");
    scanf("%lf", &valeur);
    
    switch(choix) {
        case 1:
            resultat = (valeur * 9/5) + 32;
            printf("%.2lf °C = %.2lf °F\n", valeur, resultat);
            break;
        case 2:
            resultat = (valeur - 32) * 5/9;
            printf("%.2lf °F = %.2lf °C\n", valeur, resultat);
            break;
        case 3:
            resultat = valeur + 273.15;
            printf("%.2lf °C = %.2lf K\n", valeur, resultat);
            break;
        case 4:
            resultat = valeur - 273.15;
            printf("%.2lf K = %.2lf °C\n", valeur, resultat);
            break;
        default:
            printf("Option invalide!\n");
    }
}

// Fonctions de conversion de poids
void convertirPoids() {
    int choix;
    double valeur, resultat;
    
    printf("\n=== CONVERSION DE POIDS ===\n");
    printf("1. Kilogrammes vers Livres\n");
    printf("2. Livres vers Kilogrammes\n");
    printf("3. Grammes vers Onces\n");
    printf("4. Onces vers Grammes\n");
    printf("Choisissez une option (1-4): ");
    scanf("%d", &choix);
    
    printf("Entrez la valeur a convertir: ");
    scanf("%lf", &valeur);
    
    switch(choix) {
        case 1:
            resultat = valeur * 2.20462;
            printf("%.2lf kg = %.2lf lb\n", valeur, resultat);
            break;
        case 2:
            resultat = valeur / 2.20462;
            printf("%.2lf lb = %.2lf kg\n", valeur, resultat);
            break;
        case 3:
            resultat = valeur * 0.035274;
            printf("%.2lf g = %.2lf oz\n", valeur, resultat);
            break;
        case 4:
            resultat = valeur / 0.035274;
            printf("%.2lf oz = %.2lf g\n", valeur, resultat);
            break;
        default:
            printf("Option invalide!\n");
    }
}

// Fonctions de conversion de longueur
void convertirLongueur() {
    int choix;
    double valeur, resultat;
    
    printf("\n=== CONVERSION DE LONGUEUR ===\n");
    printf("1. Metres vers Pieds\n");
    printf("2. Pieds vers Metres\n");
    printf("3. Kilometres vers Miles\n");
    printf("4. Miles vers Kilometres\n");
    printf("Choisissez une option (1-4): ");
    scanf("%d", &choix);
    
    printf("Entrez la valeur a convertir: ");
    scanf("%lf", &valeur);
    
    switch(choix) {
        case 1:
            resultat = valeur * 3.28084;
            printf("%.2lf m = %.2lf pieds\n", valeur, resultat);
            break;
        case 2:
            resultat = valeur / 3.28084;
            printf("%.2lf pieds = %.2lf m\n", valeur, resultat);
            break;
        case 3:
            resultat = valeur * 0.621371;
            printf("%.2lf km = %.2lf miles\n", valeur, resultat);
            break;
        case 4:
            resultat = valeur / 0.621371;
            printf("%.2lf miles = %.2lf km\n", valeur, resultat);
            break;
        default:
            printf("Option invalide!\n");
    }
}

// Structure pour stocker une date
struct Date {
    int jour;
    int mois;
    int annee;
};

// Vérifier si une année est bissextile
bool estBissextile(int annee) {
    return (annee % 4 == 0 && annee % 100 != 0) || (annee % 400 == 0);
}

// Obtenir le nombre de jours dans un mois
int joursDansMois(int mois, int annee) {
    int jours[] = {31, 28, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31};
    if (mois == 2 && estBissextile(annee)) {
        return 29;
    }
    return jours[mois - 1];
}

// Valider une date
bool estDateValide(int jour, int mois, int annee) {
    if (annee < 1 || mois < 1 || mois > 12 || jour < 1) {
        return false;
    }
    return jour <= joursDansMois(mois, annee);
}

// Calculer le nombre de jours entre deux dates
int calculerDifferenceJours(struct Date date1, struct Date date2) {
    // Convertir chaque date en nombre de jours depuis une date de référence
    long int n1 = date1.annee * 365 + date1.jour;
    for (int i = 0; i < date1.mois - 1; i++) {
        n1 += joursDansMois(i + 1, date1.annee);
    }
    
    long int n2 = date2.annee * 365 + date2.jour;
    for (int i = 0; i < date2.mois - 1; i++) {
        n2 += joursDansMois(i + 1, date2.annee);
    }
    
    // Ajouter un jour pour chaque année bissextile
    for (int i = 1; i < date1.annee; i++) {
        if (estBissextile(i)) n1++;
    }
    for (int i = 1; i < date2.annee; i++) {
        if (estBissextile(i)) n2++;
    }
    
    return abs(n2 - n1);
}

// Afficher l'âge en années, mois et jours
void afficherAge(struct Date naissance) {
    time_t maintenant;
    time(&maintenant);
    struct tm *tm_maintenant = localtime(&maintenant);
    
    int annee_actuelle = tm_maintenant->tm_year + 1900;
    int mois_actuel = tm_maintenant->tm_mon + 1;
    int jour_actuel = tm_maintenant->tm_mday;
    
    int annees = annee_actuelle - naissance.annee;
    int mois = mois_actuel - naissance.mois;
    int jours = jour_actuel - naissance.jour;
    
    if (jours < 0) {
        mois--;
        // Ajouter les jours du mois précédent
        int mois_precedent = (mois_actuel == 1) ? 12 : mois_actuel - 1;
        int annee_mois_precedent = (mois_actuel == 1) ? annee_actuelle - 1 : annee_actuelle;
        jours += joursDansMois(mois_precedent, annee_mois_precedent);
    }
    
    if (mois < 0) {
        annees--;
        mois += 12;
    }
    
    printf("Age: %d ans, %d mois, %d jours\n", annees, mois, jours);
}

// Fonction pour la calculatrice de temps
void calculerTemps() {
    int choix;
    double valeur, resultat;
    
    printf("\n=== CALCULATRICE DE TEMPS ===\n");
    printf("1. Conversion entre unites de temps (secondes, minutes, heures, etc.)\n");
    printf("2. Calculer la duree entre deux dates (format: JJ MM AAAA)\n");
    printf("3. Ajouter/soustraire du temps (format: JJ HH MM SS)\n");
    printf("4. Calculer l'age a partir d'une date de naissance (format: JJ MM AAAA)\n");
    printf("5. Additionner plusieurs durees\n");
    printf("\nEntrez votre choix (1-5): ");
    scanf("%d", &choix);
    
    switch(choix) {
        case 1: {
            // Conversion entre unités de temps
            int unite_source, unite_cible;
            printf("\n=== CONVERSION D'UNITE DE TEMPS ===\n");
            printf("Unites disponibles :\n");
            printf("1. Secondes (s)\n2. Minutes (min)\n3. Heures (h)\n4. Jours (j)\n5. Semaines (sem)\n");
            
            printf("\n-- Conversion --\n");
            printf("Choisissez l'unite source (1-5): ");
            if (scanf("%d", &unite_source) != 1 || unite_source < 1 || unite_source > 5) {
                printf("Erreur: Unite source invalide.\n");
                while (getchar() != '\n'); // Nettoyer le buffer
                return;
            }
            
            printf("Entrez la valeur a convertir (nombre positif) : ");
            if (scanf("%lf", &valeur) != 1 || valeur < 0) {
                printf("Erreur: Valeur invalide. Veuillez entrer un nombre positif.\n");
                while (getchar() != '\n');
                return;
            }
            
            printf("Choisissez l'unite cible (1-5): ");
            if (scanf("%d", &unite_cible) != 1 || unite_cible < 1 || unite_cible > 5) {
                printf("Erreur: Unite cible invalide.\n");
                while (getchar() != '\n');
                return;
            }
            
            // Conversion en secondes comme unité de base
            double en_secondes;
            switch(unite_source) {
                case 1: en_secondes = valeur; break;
                case 2: en_secondes = valeur * 60; break;
                case 3: en_secondes = valeur * 3600; break;
                case 4: en_secondes = valeur * 86400; break;
                case 5: en_secondes = valeur * 604800; break;
                default: 
                    printf("Unite source invalide!\n");
                    return;
            }
            
            // Conversion de secondes vers l'unité cible
            switch(unite_cible) {
                case 1: resultat = en_secondes; break;
                case 2: resultat = en_secondes / 60; break;
                case 3: resultat = en_secondes / 3600; break;
                case 4: resultat = en_secondes / 86400; break;
                case 5: resultat = en_secondes / 604800; break;
                default: 
                    printf("Unite cible invalide!\n");
                    return;
            }
            
            char* unites[] = {"secondes", "minutes", "heures", "jours", "semaines"};
            printf("%.2lf %s = %.6lf %s\n", 
                  valeur, unites[unite_source-1], 
                  resultat, unites[unite_cible-1]);
            break;
        }
            
        case 2: {
            // Calcul de durée entre deux dates
            struct Date date1, date2;
            printf("\n=== CALCUL DE DUREE ENTRE DEUX DATES ===\n");
            printf("Format : JJ MM AAAA (ex: 19 09 2023)\n");
            printf("----------------------------------\n");
            
            printf("Premiere date (JJ MM AAAA)    : ");
            if (scanf("%d %d %d", &date1.jour, &date1.mois, &date1.annee) != 3) {
                printf("Erreur: Format de date invalide.\n");
                while (getchar() != '\n');
                return;
            }
            
            if (!estDateValide(date1.jour, date1.mois, date1.annee)) {
                printf("Erreur: Premiere date invalide!\n");
                return;
            }
            
            printf("Deuxieme date (JJ MM AAAA)    : ");
            if (scanf("%d %d %d", &date2.jour, &date2.mois, &date2.annee) != 3) {
                printf("Erreur: Format de date invalide.\n");
                while (getchar() != '\n');
                return;
            }
            
            if (!estDateValide(date2.jour, date2.mois, date2.annee)) {
                printf("Erreur: Deuxieme date invalide!\n");
                return;
            }
            
            int jours = calculerDifferenceJours(date1, date2);
            int semaines = jours / 7;
            int mois = (date2.annee - date1.annee) * 12 + (date2.mois - date1.mois);
            if (date2.jour < date1.jour) mois--;
            
            printf("\nDuree entre les deux dates:\n");
            printf("- %d jours\n", jours);
            printf("- %d semaines et %d jours\n", semaines, jours % 7);
            printf("- Environ %d mois\n", mois);
            break;
        }
            
        case 3: {
            // Ajout/soustraction de temps
            int operation;
            printf("\n=== AJOUT/SOUSTRACTION DE TEMPS ===\n");
            printf("1. Ajouter du temps a la date actuelle\n");
            printf("2. Soustraire du temps a la date actuelle\n");
            printf("\nChoisissez une operation (1-2): ");
            if (scanf("%d", &operation) != 1) {
                // Nettoyer le buffer d'entrée en cas d'erreur
                while (getchar() != '\n');
                printf("Erreur: Veuillez entrer un nombre.\n");
                return;
            }
            
            if (operation != 1 && operation != 2) {
                printf("Operation invalide!\n");
                return;
            }
            
            int jours, heures, minutes, secondes;
            printf("\nFormat : JJ HH MM SS (ex: 1 2 30 0 = 1 jour, 2 heures et 30 minutes)\n");
            printf("Entrez la duree a %s : ", 
                  (operation == 1) ? "ajouter" : "soustraire");
            if (scanf("%d %d %d %d", &jours, &heures, &minutes, &secondes) != 4) {
                printf("Erreur: Format de duree invalide.\n");
                while (getchar() != '\n');
                return;
            }
            
            // Validation des valeurs
            if (jours < 0 || heures < 0 || minutes < 0 || secondes < 0) {
                printf("Erreur: Les valeurs ne peuvent pas etre negatives.\n");
                return;
            }
            
            time_t maintenant;
            time(&maintenant);
            struct tm *tm_maintenant = localtime(&maintenant);
            
            // Ajuster le temps actuel
            if (operation == 1) {
                tm_maintenant->tm_mday += jours;
                tm_maintenant->tm_hour += heures;
                tm_maintenant->tm_min += minutes;
                tm_maintenant->tm_sec += secondes;
            } else {
                tm_maintenant->tm_mday -= jours;
                tm_maintenant->tm_hour -= heures;
                tm_maintenant->tm_min -= minutes;
                tm_maintenant->tm_sec -= secondes;
            }
            
            // Normaliser la structure tm
            mktime(tm_maintenant);
            
            printf("Resultat: %s", asctime(tm_maintenant));
            break;
        }
            
        case 4: {
            // Calcul d'âge
            struct Date naissance;
            printf("\n=== CALCUL D'AGE ===\n");
            printf("Format : JJ MM AAAA (ex: 15 05 1990)\n");
            printf("--------------------------------\n");
            printf("Entrez votre date de naissance (JJ MM AAAA) : ");
            if (scanf("%d %d %d", &naissance.jour, &naissance.mois, &naissance.annee) != 3) {
                printf("Erreur: Format de date invalide.\n");
                while (getchar() != '\n');
                return;
            }
            
            if (!estDateValide(naissance.jour, naissance.mois, naissance.annee)) {
                printf("Erreur: Date de naissance invalide!\n");
                return;
            }
            
            time_t maintenant;
            time(&maintenant);
            struct tm *tm_maintenant = localtime(&maintenant);
            
            // Vérifier si la date de naissance est dans le futur
            if (naissance.annee > (tm_maintenant->tm_year + 1900) ||
                (naissance.annee == (tm_maintenant->tm_year + 1900) && 
                 naissance.mois > (tm_maintenant->tm_mon + 1)) ||
                (naissance.annee == (tm_maintenant->tm_year + 1900) && 
                 naissance.mois == (tm_maintenant->tm_mon + 1) && 
                 naissance.jour > tm_maintenant->tm_mday)) {
                printf("Erreur: La date de naissance est dans le futur!\n");
                return;
            }
            
            afficherAge(naissance);
            break;
        }
            
        case 5: {
            // Addition de plusieurs durées
            printf("\n=== ADDITION DE PLUSIEURS DUREES ===\n");
            printf("Entrez les durees au format JJ HH MM SS (ex: 0 2 30 0 pour 2h30)\n");
            printf("Entrez '0 0 0 0' pour terminer la saisie\n\n");
            
            int total_jours = 0, total_heures = 0, total_minutes = 0, total_secondes = 0;
            int jours, heures, minutes, secondes;
            int compteur = 0;
            
            while (1) {
                printf("Duree #%d (ou 0 0 0 0 pour terminer) : ", compteur + 1);
                if (scanf("%d %d %d %d", &jours, &heures, &minutes, &secondes) != 4) {
                    printf("Format invalide. Veuillez reessayer.\n");
                    while (getchar() != '\n'); // Nettoyer le buffer
                    continue;
                }
                
                // Vérifier si c'est la fin de la saisie
                if (jours == 0 && heures == 0 && minutes == 0 && secondes == 0) {
                    if (compteur == 0) {
                        printf("Aucune duree saisie.\n");
                    }
                    break;
                }
                
                // Validation des valeurs
                if (jours < 0 || heures < 0 || minutes < 0 || secondes < 0) {
                    printf("Erreur: Les valeurs ne peuvent pas etre negatives.\n");
                    continue;
                }
                
                // Ajouter à la somme totale
                total_jours += jours;
                total_heures += heures;
                total_minutes += minutes;
                total_secondes += secondes;
                compteur++;
            }
            
            if (compteur == 0) break; // Sortir si aucune durée n'a été saisie
            
            // Normaliser les unités (convertir les secondes en minutes, etc.)
            total_minutes += total_secondes / 60;
            total_secondes = total_secondes % 60;
            
            total_heures += total_minutes / 60;
            total_minutes = total_minutes % 60;
            
            total_jours += total_heures / 24;
            total_heures = total_heures % 24;
            
            // Afficher le résultat
            printf("\n=== RESULTAT DE L'ADDITION ===\n");
            printf("Duree totale : %d jours, %d heures, %d minutes, %d secondes\n",
                  total_jours, total_heures, total_minutes, total_secondes);
            
            // Conversion en différentes unités
            long total_en_secondes = ((long)total_jours * 24 * 3600) + 
                                   (total_heures * 3600) + 
                                   (total_minutes * 60) + 
                                   total_secondes;
            
            double total_en_minutes = total_en_secondes / 60.0;
            double total_en_heures = total_en_secondes / 3600.0;
            double total_en_jours = total_en_secondes / 86400.0;
            double total_en_semaines = total_en_secondes / 604800.0;
            
            printf("\nEquivalences :\n");
            printf("- Secondes : %ld s\n", total_en_secondes);
            printf("- Minutes  : %.2f min\n", total_en_minutes);
            printf("- Heures   : %.2f h\n", total_en_heures);
            printf("- Jours    : %.2f j\n", total_en_jours);
            printf("- Semaines : %.2f sem\n", total_en_semaines);
            
            break;
        }
            
        default:
            printf("Option invalide!\n");
    }
}

// Fonction pour les opérations sur les bits
void operationsBits() {
    int a, b, choix, resultat;
    
    printf("\n=== OPERATIONS SUR LES BITS ===\n");
    printf("Entrez le premier nombre entier: ");
    scanf("%d", &a);
    printf("Entrez le deuxieme nombre entier: ");
    scanf("%d", &b);
    
    printf("\n1. ET logique (&)\n");
    printf("2. OU logique (|)\n");
    printf("3. OU exclusif (^)\n");
    printf("4. Decalage a gauche (<<)\n");
    printf("5. Decalage a droite (>>)\n");
    printf("Choisissez une operation (1-5): ");
    scanf("%d", &choix);
    
    switch(choix) {
        case 1:
            resultat = a & b;
            printf("%d & %d = %d\n", a, b, resultat);
            break;
        case 2:
            resultat = a | b;
            printf("%d | %d = %d\n", a, b, resultat);
            break;
        case 3:
            resultat = a ^ b;
            printf("%d ^ %d = %d\n", a, b, resultat);
            break;
        case 4:
            resultat = a << b;
            printf("%d << %d = %d\n", a, b, resultat);
            break;
        case 5:
            resultat = a >> b;
            printf("%d >> %d = %d\n", a, b, resultat);
            break;
        default:
            printf("Operation invalide!\n");
    }
}

int main() {
    int choix;
    
    do {
        printf("\n=== CONVERTISSEUR UNIVERSEL ===\n");
        printf("1. Conversions de temperature\n");
        printf("2. Conversions de poids\n");
        printf("3. Conversions de longueur\n");
        printf("4. Operations sur les bits\n");
        printf("5. Calculatrice de temps\n");
        printf("0. Quitter\n");
        printf("Choisissez une option (0-5): ");
        scanf("%d", &choix);
        
        switch(choix) {
            case 1:
                convertirTemperature();
                break;
            case 2:
                convertirPoids();
                break;
            case 3:
                convertirLongueur();
                break;
            case 4:
                operationsBits();
                break;
            case 5:
                calculerTemps();
                break;
            case 0:
                printf("Au revoir!\n");
                break;
            default:
                printf("Option invalide! Veuillez reessayer.\n");
        }
    } while(choix != 0);
    
    return 0;
}
