import customtkinter as ctk
from tkinter import ttk
from src.gui.conversion_widget import ConversionWidget
from src.core.converters import UnitCategory

class MainWindow:
    def __init__(self, parent):
        self.parent = parent
        self.setup_ui()
        
    def setup_ui(self):
        # Configuration de la grille principale
        self.parent.grid_rowconfigure(0, weight=1)
        self.parent.grid_columnconfigure(1, weight=1)
        
        # Création de la barre latérale
        self.sidebar = ctk.CTkFrame(self.parent, width=200, corner_radius=0)
        self.sidebar.grid(row=0, column=0, rowspan=4, sticky="nsew")
        self.sidebar.grid_rowconfigure(4, weight=1)
        
        # Titre de l'application
        self.logo_label = ctk.CTkLabel(
            self.sidebar, 
            text="Convertisseur\nUniversel",
            font=ctk.CTkFont(size=20, weight="bold")
        )
        self.logo_label.grid(row=0, column=0, padx=20, pady=(20, 10))
        
        # Boutons de navigation
        self.nav_buttons = []
        nav_items = [
            ("Température", "thermometer"),
            ("Poids", "scale"),
            ("Longueur", "ruler"),
            ("Temps", "clock"),
            ("Bits", "binary")
        ]
        
        for i, (text, _) in enumerate(nav_items, 1):
            btn = ctk.CTkButton(
                self.sidebar,
                text=text,
                command=lambda x=text.lower(): self.show_frame(x),
                corner_radius=10,
                height=40,
                anchor="w"
            )
            btn.grid(row=i, column=0, padx=20, pady=5, sticky="ew")
            self.nav_buttons.append(btn)
        
        # Bouton de thème
        self.theme_switch = ctk.CTkSwitch(
            self.sidebar, 
            text="Mode Sombre",
            command=self.toggle_theme
        )
        self.theme_switch.grid(row=len(nav_items)+1, column=0, padx=20, pady=10)
        
        # Zone de contenu principal avec onglets
        self.tabview = ctk.CTkTabview(self.parent, corner_radius=0)
        self.tabview.grid(row=0, column=1, sticky="nsew")
        self.tabview.grid_rowconfigure(0, weight=1)
        self.tabview.grid_columnconfigure(0, weight=1)
        
        # Créer les onglets
        self.tabs = {
            "Accueil": self.tabview.add("Accueil"),
            "Température": self.tabview.add("Température"),
            "Longueur": self.tabview.add("Longueur"),
            "Poids": self.tabview.add("Poids"),
            "Temps": self.tabview.add("Temps"),
            "Données": self.tabview.add("Données")
        }
        
        # Configurer la grille pour chaque onglet
        for tab in self.tabs.values():
            tab.grid_columnconfigure(0, weight=1)
            tab.grid_rowconfigure(0, weight=1)
        
        # Afficher la page d'accueil
        self.show_home()
        
        # Créer les widgets de conversion pour chaque catégorie
        self.create_conversion_widgets()
        
        # Afficher l'onglet Accueil par défaut
        self.tabview.set("Accueil")
    
    def show_frame(self, frame_name):
        """Affiche l'onglet correspondant au bouton sélectionné"""
        # Mapper les noms des boutons aux onglets
        tab_mapping = {
            "température": "Température",
            "poids": "Poids",
            "longueur": "Longueur",
            "temps": "Temps",
            "bits": "Données"
        }
        
        # Trouver l'onglet correspondant
        tab_name = tab_mapping.get(frame_name.lower())
        if tab_name and tab_name in self.tabs:
            self.tabview.set(tab_name)
    
    def show_home(self):
        """Affiche la page d'accueil"""
        # Créer un frame pour le contenu de l'onglet Accueil
        home_frame = ctk.CTkFrame(self.tabs["Accueil"], fg_color="transparent")
        home_frame.grid(row=0, column=0, sticky="nsew", padx=20, pady=20)
        home_frame.grid_columnconfigure(0, weight=1)
        
        # Titre de bienvenue
        welcome_label = ctk.CTkLabel(
            home_frame,
            text="Bienvenue dans le Convertisseur Universel",
            font=ctk.CTkFont(size=24, weight="bold")
        )
        welcome_label.grid(row=0, column=0, pady=(0, 20))
        
        # Description
        description = (
            "Cette application vous permet de convertir facilement entre différentes unités de mesure.\n\n"
            "Sélectionnez une catégorie dans le menu de gauche pour commencer :\n"
            "• Température : Convertir entre Celsius, Fahrenheit, Kelvin\n"
            "• Longueur : Convertir entre mètres, kilomètres, pieds, pouces, etc.\n"
            "• Poids : Convertir entre kilogrammes, grammes, livres, onces, etc.\n"
            "• Temps : Convertir entre secondes, minutes, heures, jours, etc.\n"
            "• Données : Convertir entre octets, kilo-octets, mégaoctets, etc.\n\n"
            "Utilisez le bouton ⇅ pour inverser les unités de conversion."
        )
        
        description_label = ctk.CTkLabel(
            home_frame,
            text=description,
            justify="left",
            font=ctk.CTkFont(size=14)
        )
        description_label.grid(row=1, column=0, sticky="w", pady=10)
        
        # Aperçu des fonctionnalités
        features_frame = ctk.CTkFrame(home_frame, corner_radius=10)
        features_frame.grid(row=2, column=0, sticky="ew", pady=20)
        
        features_title = ctk.CTkLabel(
            features_frame,
            text="Fonctionnalités clés :",
            font=ctk.CTkFont(size=16, weight="bold")
        )
        features_title.pack(anchor="w", padx=10, pady=(10, 5))
        
        features = [
            "Interface moderne et intuitive",
            "Conversion rapide et précise",
            "Historique des conversions récentes",
            "Thème clair/sombre",
            "Support de nombreuses unités de mesure"
        ]
        
        for feature in features:
            ctk.CTkLabel(
                features_frame,
                text=f"• {feature}",
                justify="left"
            ).pack(anchor="w", padx=20, pady=2)
        
    def create_conversion_widgets(self):
        """Crée les widgets de conversion pour chaque catégorie"""
        # Widget pour la température
        temp_widget = ConversionWidget(
            self.tabs["Température"],
            category=UnitCategory.TEMPERATURE,
            title="Conversion de température"
        )
        temp_widget.grid(row=0, column=0, sticky="nsew", padx=20, pady=20)
        
        # Widget pour la longueur
        length_widget = ConversionWidget(
            self.tabs["Longueur"],
            category=UnitCategory.LENGTH,
            title="Conversion de longueur"
        )
        length_widget.grid(row=0, column=0, sticky="nsew", padx=20, pady=20)
        
        # Widget pour le poids
        weight_widget = ConversionWidget(
            self.tabs["Poids"],
            category=UnitCategory.WEIGHT,
            title="Conversion de poids"
        )
        weight_widget.grid(row=0, column=0, sticky="nsew", padx=20, pady=20)
        
        # Widget pour le temps
        time_widget = ConversionWidget(
            self.tabs["Temps"],
            category=UnitCategory.TIME,
            title="Conversion de temps"
        )
        time_widget.grid(row=0, column=0, sticky="nsew", padx=20, pady=20)
        
        # Widget pour les données
        data_widget = ConversionWidget(
            self.tabs["Données"],
            category=UnitCategory.DATA,
            title="Conversion de données"
        )
        data_widget.grid(row=0, column=0, sticky="nsew", padx=20, pady=20)
    
    def toggle_theme(self):
        """Bascule entre les thèmes clair et sombre"""
        if ctk.get_appearance_mode() == "Dark":
            ctk.set_appearance_mode("Light")
            self.theme_switch.configure(text="Mode Clair")
        else:
            ctk.set_appearance_mode("Dark")
            self.theme_switch.configure(text="Mode Sombre")
