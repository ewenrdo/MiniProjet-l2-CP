import requests
import os

racine = r"C:\Users\asus\OneDrive\Documents\code\CPTP2\l2-conduite-projet-mini-projet-guide\Livres"

def isbnValide(isbn) :
    if isbn == "" :
        return False
    lien = requests.get('https://isbnsearch.org/isbn/' + isbn)
    return lien.status_code == 200

def extraireISBN(dossier, f) :
    isbn = ""
    with open(os.path.join(dossier, f), "r", encoding="utf-8") as f:
        for ligne in f:
            if "ISBN" in ligne :
                tabLigne = ligne.split(':')
                for i in tabLigne[-1] :
                    if (i.isdigit()) :
                        isbn += i
    return isbn

def extraireNomFichier(f) :
    fichierSplit = str(f).split("\\")
    fichierSplit = fichierSplit[-1].split('.')
    return fichierSplit[0]

def extraireNomLivre(dossier, f) :
    with open(os.path.join(dossier, f), "r", encoding="utf-8") as f:
        ligne = [i for i in f]
        return ligne[0]


for dossier, sous_dossiers, fichiers in os.walk(racine):
    for f in fichiers:
        if os.path.join(dossier, f)[-4:] == ".rst":
            isbn = extraireISBN(dossier, f)
            nomFichier = extraireNomFichier(f)
            if not isbnValide(isbn) :
                print(f"\033[31mISBN inexistant dans {nomFichier}\033[0m")
            else :
                print(f"\033[32mISBN existant dans {nomFichier}\033[0m")
            print(extraireNomLivre(dossier,f))


