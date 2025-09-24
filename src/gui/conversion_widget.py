import customtkinter as ctk
from typing import Dict, List, Optional, Callable, Tuple
from tkinter import ttk
from src.core.converters import UnitCategory, converter

class ConversionWidget(ctk.CTkFrame):
    """Widget réutilisable pour la conversion d'unités"""
    
    def __init__(
        self, 
        master, 
        category: UnitCategory,
        title: str = "Conversion",
        **kwargs
    ):
        super().__init__(master, **kwargs)
        self.category = category
        self.title = title
        self.setup_ui()
    
    def setup_ui(self):
        # Configuration de la grille
        self.grid_columnconfigure(1, weight=1)
        
        # Titre
        self.title_label = ctk.CTkLabel(
            self, 
            text=self.title,
            font=ctk.CTkFont(size=16, weight="bold")
        )
        self.title_label.grid(row=0, column=0, columnspan=3, pady=(0, 10), sticky="w")
        
        # Entrée de valeur
        self.entry_var = ctk.StringVar()
        self.entry = ctk.CTkEntry(
            self,
            textvariable=self.entry_var,
            placeholder_text="Valeur à convertir"
        )
        self.entry.grid(row=1, column=0, padx=(0, 10), sticky="ew")
        
        # Menu déroulant pour l'unité source
        self.from_unit_var = ctk.StringVar()
        self.from_unit_menu = ctk.CTkOptionMenu(
            self,
            values=["Sélectionner une unité"],
            variable=self.from_unit_var,
            command=self.on_unit_change
        )
        self.from_unit_menu.grid(row=1, column=1, padx=10, sticky="ew")
        
        # Bouton d'échange
        self.swap_btn = ctk.CTkButton(
            self,
            text="⇅",
            width=40,
            command=self.swap_units
        )
        self.swap_btn.grid(row=1, column=2, padx=(10, 0), sticky="e")
        
        # Menu déroulant pour l'unité cible
        self.to_unit_var = ctk.StringVar()
        self.to_unit_menu = ctk.CTkOptionMenu(
            self,
            values=["Sélectionner une unité"],
            variable=self.to_unit_var,
            command=self.on_unit_change
        )
        self.to_unit_menu.grid(row=2, column=1, padx=10, pady=10, sticky="ew")
        
        # Résultat
        self.result_var = ctk.StringVar(value="Résultat apparaîtra ici")
        self.result_label = ctk.CTkLabel(
            self,
            textvariable=self.result_var,
            font=ctk.CTkFont(size=14)
        )
        self.result_label.grid(row=3, column=0, columnspan=3, pady=(10, 0), sticky="w")
        
        # Bouton de conversion
        self.convert_btn = ctk.CTkButton(
            self,
            text="Convertir",
            command=self.convert
        )
        self.convert_btn.grid(row=4, column=0, columnspan=3, pady=(15, 0), sticky="ew")
        
        # Initialiser les unités
        self.update_unit_menus()
    
    def update_unit_menus(self):
        """Met à jour les menus déroulants avec les unités de la catégorie"""
        units = converter.get_units_by_category(self.category)
        
        # Sauvegarder les sélections actuelles
        current_from = self.from_unit_var.get()
        current_to = self.to_unit_var.get()
        
        # Mettre à jour les menus
        self.from_unit_menu.configure(values=units)
        self.to_unit_menu.configure(values=units)
        
        # Restaurer les sélections si elles sont toujours valides
        if current_from in units:
            self.from_unit_var.set(current_from)
        elif units:
            self.from_unit_var.set(units[0])
            
        if current_to in units and current_to != current_from:
            self.to_unit_var.set(current_to)
        elif len(units) > 1:
            self.to_unit_var.set(units[1] if len(units) > 1 else units[0])
    
    def on_unit_change(self, *args):
        """Appelé quand une unité est modifiée"""
        # Empêcher la sélection de la même unité dans les deux menus
        if self.from_unit_var.get() == self.to_unit_var.get():
            if args[0] == self.from_unit_var.get():
                # Trouver une autre unité à sélectionner pour la cible
                units = converter.get_units_by_category(self.category)
                if len(units) > 1:
                    other_units = [u for u in units if u != self.from_unit_var.get()]
                    if other_units:
                        self.to_unit_var.set(other_units[0])
            else:
                # Même logique si c'est la cible qui a changé
                units = converter.get_units_by_category(self.category)
                if len(units) > 1:
                    other_units = [u for u in units if u != self.to_unit_var.get()]
                    if other_units:
                        self.from_unit_var.set(other_units[0])
    
    def swap_units(self):
        """Échange les unités source et cible"""
        from_unit = self.from_unit_var.get()
        to_unit = self.to_unit_var.get()
        
        if from_unit and to_unit and from_unit != to_unit:
            self.from_unit_var.set(to_unit)
            self.to_unit_var.set(from_unit)
            
            # Si une conversion a déjà été effectuée, échanger aussi la valeur et le résultat
            try:
                current_result = self.result_var.get()
                if current_result and current_result != "Résultat apparaîtra ici":
                    self.entry_var.set(current_result.split(" ")[0])
                    self.convert()
            except:
                pass
    
    def convert(self):
        """Effectue la conversion"""
        try:
            value = float(self.entry_var.get().replace(",", "."))
            from_unit = self.from_unit_var.get()
            to_unit = self.to_unit_var.get()
            
            if not from_unit or not to_unit:
                self.result_var.set("Veuillez sélectionner des unités valides")
                return
                
            # Conversion spéciale pour la température (qui n'est pas linéaire)
            if self.category == UnitCategory.TEMPERATURE:
                result = self.convert_temperature(value, from_unit, to_unit)
            else:
                # Conversion standard pour les autres unités
                result = converter.convert(value, from_unit, to_unit)
            
            # Formater le résultat
            self.result_var.set(f"{value:.4f} {from_unit} = {result:.4f} {to_unit}")
            
        except ValueError as e:
            self.result_var.set("Erreur: Valeur invalide")
        except Exception as e:
            self.result_var.set(f"Erreur: {str(e)}")
    
    def convert_temperature(self, value: float, from_unit: str, to_unit: str) -> float:
        """Conversion spéciale pour la température"""
        # Convertir d'abord en Celsius
        if from_unit == "celsius":
            celsius = value
        elif from_unit == "fahrenheit":
            celsius = (value - 32) * 5/9
        elif from_unit == "kelvin":
            celsius = value - 273.15
        else:
            raise ValueError(f"Unité de température non supportée: {from_unit}")
        
        # Puis convertir de Celsius vers l'unité cible
        if to_unit == "celsius":
            return celsius
        elif to_unit == "fahrenheit":
            return (celsius * 9/5) + 32
        elif to_unit == "kelvin":
            return celsius + 273.15
        else:
            raise ValueError(f"Unité de température non supportée: {to_unit}")
