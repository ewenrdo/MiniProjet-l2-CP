import requests

def isbnValide(isbn) :

    lien = requests.get('https://isbnsearch.org/isbn/' + isbn)
    return lien.status_code == 200
