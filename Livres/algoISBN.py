import requests
import os

def isbnValide(isbn) :
    if isbn == "" :
        return False
    lien = requests.get('https://isbnsearch.org/isbn/' + isbn)
    return lien.status_code == 200

racine = r"C:\Users\asus\OneDrive\Documents\code\CPTP2\l2-conduite-projet-mini-projet-guide\Livres"

for dossier, sous_dossiers, fichiers in os.walk(racine):
    for f in fichiers:
        if os.path.join(dossier, f)[-4:] == ".rst":
            isbn = ""
            with open(os.path.join(dossier, f), "r", encoding="utf-8") as f:
                for ligne in f:
                    if "ISBN" in ligne :
                        tabLigne = ligne.split(':')
                        for i in tabLigne[-1] :
                            if (i.isdigit()) :
                                isbn += i

                print(isbnValide(isbn))


