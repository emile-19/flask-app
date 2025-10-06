# Pour le bar simply


import os


# === Demander les informations ===
try:
   with open("runner.txt", "a", encoding="utf-8") as fichier:
       while True:
           barsimp = input("Que voulez-vous?(entrer un point quand vous avez fini) ")


           if barsimp.lower() == ".":
               fichier.write(f"{'-'*40}\n")
               break
               

           # === Formatage de la réponse ===
           reponse_formatee = (
               f"- [ ] Bar simply     : {barsimp}\n"
           )


           # === Sauvegarde immédiate dans le fichier ===
           fichier.write(reponse_formatee)


   # === Fin de la boucle ===
   print("Vos réponses ont été envoyée au runner.")
   


except Exception as e:
   print("Une erreur est survenue :", e)
