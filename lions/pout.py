# Pour la poutinerie


import os


# === Demander les informations ===
try:
   with open("runner.txt", "a", encoding="utf-8") as fichier:
       while True:
           pout = input("Que voulez-vous?(entrer un point quand vous avez fini) ")


           if pout.lower() == ".":
               fichier.write(f"{'-'*40}\n")
               break


           # === Formatage de la rÃ©ponse ===
           reponse_formatee = (
               f"- [ ] Poutinerie     : {pout}\n"
           )


           # === Sauvegarde immÃ©diate dans le fichier ===
           fichier.write(reponse_formatee)


   # === Fin de la boucle ===
   print("Vos réponses ont été envoyée au runner.")


except Exception as e:
   print("\nâŒ Une erreur est survenue :", e)
