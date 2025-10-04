## 1. Créer un fork
Chaque contributeur doit **forker CE dépôt** (*Applications*) sur son propre compte GitLab. Forkez **le dépôt** via le bouton `Créer une bifurcation`  

:warning:  **Ne forkez pas le dépôt principal**, uniquement ce fork.
## 2. Ouvrir un ticket avant toute modification
Avant de commencer à coder ou à écrire un fichier :
- Créez un **ticket** avec le label `Application`.  
- Indiquez le **nom**, une **courte description** et éventuellement un **lien officiel** de l’application.  
- Attendez un retour/accord des autres membres avant de passer à la suite.

👉 Objectif : éviter les doublons et valider ensemble la pertinence.
## 3. Travailler sur une branche dédiée
- Clonez votre fork en local (changez l'adresse URL avec l'adresse de votre fork):

     ```bash
     git clone https://URL_DU_FORK
     ```
- Dans **votre** fork, créez une nouvelle branche à partir de `main` :

     ```bash
     git checkout -b nom-de-votre-branche
     ```

  ##### Ensuite
- Ajoutez ou modifiez les fichiers .rst nécessaires (par ex. une nouvelle application dans `Applications/`).
- Respectez la structure proposée (voir dossier `Applications` pour un exemple), ne pas utiliser les accents, les espaces pour les nom du fichier/dossier qui doivent aussi commencer par une majuscule.
- Commitez avec un message clair:
     ```bash
     git add Applications/ma-super-appli.rst
     git commit -m "Ajout de l'application Ma Super Appli"
     git push origin nom-de-votre-branche
     ```
## 4. Ouvrir un Merge Request(MR)
- Créez une Merge Request vers la branche `main` de **CE fork** *Applications* (donc pas votre fork).
- Donnez un titre et une description clairs.

:point_right: Moi et les membres valideront la MR.
## 5. Discuter et proposer
- Pour des suggestions générales (organisation, structure, etc.), utilisez le ticket déjà existant [Suggestions](https://moule.informatique.univ-paris-diderot.fr/cojocaru/l-2-conduite-projet-mini-projet-guide-applications/-/issues/30).