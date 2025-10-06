# Pour la principale


import os


# === Demander les informations ===
try:
   with open("runner.txt", "a", encoding="utf-8") as fichier:
       while True:
           princi = input("Que voulez-vous?(entrer un point quand vous avez fini) ")


           if princi.lower() == ".":
               fichier.write(f"{'-'*40}\n")
               break


           # === Formatage de la réponse ===
           reponse_formatee = (
               f"- [ ] Principale     : {princi}\n"
           )


           # === Sauvegarde immédiate dans le fichier ===
           fichier.write(reponse_formatee)


    # === Fin de la boucle ===
   print("Vos réponses ont été envoyée au runner.")


except Exception as e:
   print(" Une erreur est survenue :", e)

