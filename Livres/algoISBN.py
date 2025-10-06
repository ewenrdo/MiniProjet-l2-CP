# Ce code doit être exécuté dans le dossier "Livres"

# request permet de récupérer les données d'une page via un URL
# os permet de naviguer à travers l'arborescence du repertoire courant

import requests
import os

# racine indique le repertoire courant d'où est executé le script

racine = r"."

# entrée : String isbn
# sortie : boolean
# fonction verifiant la validité d'un ISBN

def isbnValide(isbn) :
    if isbn == "" :
        return False
    lien = requests.get('https://isbnsearch.org/isbn/' + isbn)
    return lien.status_code == 200

# entrée : String[] lignes
# sortie : String isbn
# fonction qui parcourt les lignes d'un fichier, en extrait l'ISBN et le renvoie

def extraireISBN(lignes) :
    isbn = ""
    for l in lignes:
        if "ISBN" in l :
            tabLigne = l.split(':')
            for i in tabLigne[-1] :
                if (i.isdigit()) :
                    isbn += i
    return isbn

# entrée : fichier f
# sortie : String nomFichier
# fonction qui renvoie le nom d'un fichier pris en argument

def extraireNomFichier(f) :
    fichierSplit = str(f).split("\\")
    fichierSplit = fichierSplit[-1].split('.')
    return fichierSplit[0]

# entrée : String[] lignes
# sortie : String
# fonction qui parcourt les lignes d'un fichier, extrait et renvoie le nom du livre qui y est decrit

def extraireNomLivre(lignes) :
    return lignes[0]

# entrée : dossier, fichier f
# sortie : String[] lignes
# fonction qui renvoie les lignes d'un fichier sous forme d'un tableau de chaînes de cractères

def extraireLignes(dossier,f) :
    with open(os.path.join(dossier, f), "r", encoding="utf-8") as f:
        ligne = [i for i in f]
        return ligne

# fonction main, finalisation

def main() :

    # parcourt l'arborescence des fichiers du repertoire courant
    for dossier, sous_dossiers, fichiers in os.walk(racine):
        for f in fichiers:
            # analyse uniquement les fichiers ".rst"
            if os.path.join(dossier, f)[-4:] == ".rst":
                # recupere l'ISBN et le nom de chaque fichier
                lignes = extraireLignes(dossier, f)
                isbn = extraireISBN(lignes)
                nomFichier = extraireNomFichier(f)
                # indique si chaque fichier contient bien un ISBN valide 
                # affichage avec code couleur
                if not isbnValide(isbn) :
                    print(f"\033[31mISBN inexistant dans {nomFichier}\033[0m")
                else :
                    print(f"\033[32mISBN existant dans {nomFichier}\033[0m")

# execution de main

main()




