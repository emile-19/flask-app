import tkinter as tk
from tkinter import scrolledtext, messagebox
import questionary
import os
import sys
import subprocess
from pathlib import Path

RESPONSE_FILE = Path("runner.txt")

def open_with_default_app(path: Path):
    """Ouvre un fichier avec l'application par défaut selon le système d'exploitation."""
    if not path.exists():
        path.write_text(" Fichier créé automatiquement.\n")
    if sys.platform.startswith("win"):
        os.startfile(str(path))
    elif sys.platform == "darwin":  # macOS
        subprocess.run(["open", str(path)])
    else:  # Linux
        subprocess.run(["xdg-open", str(path)])






while True:
    mdp = input("entrer votre mot de passe").strip().lower()
    if mdp == "4100517":
        break
    elif mdp == "2733":
        print("accès au runner")
        open_with_default_app(RESPONSE_FILE)
             
    else:
        print("Votre mot de passe est incorrect")
print("Bienvenue!")



choix = questionary.select(
 "Où voulez-vous recevoir votre commande?",
    choices=[
    "Bar simply",
    "Bar TDD" ,
    "Loges",
    "Nord",
    "Poutinerie",
    "Principale",
    "Sud",
    "Zone TDD",
    "Quitter"   
   ]
   ).ask()
if choix == "Bar simply":
    print("Vous êtes maintenant au bar symply")
    import barsimpl
    
elif choix == "Bar TDD":
    print("Vous êtes maintenant au bar TDD")
    import barttd
    
elif choix == "Loges":
    print("Vous êtes maintenant aux loges")
    import loge
    
elif choix == "Nord":
    print("Vous êtes maintenant Ã  la nord")
    import nord
    
elif choix == "Poutinerie":
    print("Vous êtes maintenant Ã  la poutinerie")
    import pout

elif choix == "Principale":
    print("Vous êtes maintenant Ã  la principale")
    import princip   

elif choix == "Sud":
    print("Vous êtes maintenant Ã  la sud")
    import sud
    
elif choix == "Zone TDD":
    print("Vous êtes maintenant Ã  la zone TDD")
    import zonetdd

elif choix == "Quitter":
    sys.exit()
        
    





