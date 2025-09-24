import os
import sys
import tkinter as tk
from tkinter import ttk
import customtkinter as ctk

# Ajouter le répertoire parent au chemin de recherche des modules
current_dir = os.path.dirname(os.path.abspath(__file__))
parent_dir = os.path.dirname(current_dir)
if parent_dir not in sys.path:
    sys.path.insert(0, parent_dir)

from src.gui.main_window import MainWindow

def main():
    # Configuration de l'apparence
    ctk.set_appearance_mode("System")  # Modes: "System" (standard), "Dark", "Light"
    ctk.set_default_color_theme("blue")  # Thèmes: "blue" (standard), "green", "dark-blue"
    
    # Création de la fenêtre principale
    root = ctk.CTk()
    root.title("Convertisseur Universel")
    root.geometry("1000x700")
    
    # Création de la fenêtre principale personnalisée
    app = MainWindow(root)
    
    # Démarrage de la boucle principale
    root.mainloop()

if __name__ == "__main__":
    main()
