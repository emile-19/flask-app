
# Pour la zone tdd


import os


# === Demander les informations ===
try:
   with open("runner.txt", "a", encoding="utf-8") as fichier:
       while True:
           zonetd = input("Que voulez-vous?(entrer un point quand vous avez fini) ")


           if zonetd.lower() == ".":
               fichier.write(f"{'-'*40}\n")
               break


           # === Formatage de la rÃ©ponse ===
           reponse_formatee = (
               f"- [ ] Zone TDD     : {zonetd}\n"
           )


           # === Sauvegarde immÃ©diate dans le fichier ===
           fichier.write(reponse_formatee)


   # === Fin de la boucle ===
   print("Vos réponses ont été envoyée au runner.")


except Exception as e:
   print("Une erreur est survenue :", e)
