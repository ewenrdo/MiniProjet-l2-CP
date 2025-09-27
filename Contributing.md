# Guide de contribution au projet « Mini-guide »

Avant de commencer, veuillez lire attentivement les consignes ci-dessous et consulter la [**ajouter la référence vers la liste des forks**] pour savoir où soumettre vos contributions en fonction de la catégorie concernée.


## Table des matières
- [Types de contributions](#types-de-contributions)
- [Comment contribuer ?](#comment-contribuer)
  - [Fork et Merge Request](#fork-et-merge-request)
  - [Choix du dépôt](#choix-du-dépôt)
- [Règles d'écriture et de format](#règles-décriture-et-de-format)
- [Contraintes techniques](#contraintes-techniques)
- [Droits d'auteur et copyright](#droits-dauteur-et-copyright)
- [Processus de relecture et validation](#processus-de-relecture-et-validation)
- [J'ai une question](#jai-une-question)


## Types de contributions

Nous encourageons tous types de contributions, notamment :
- Corrections de fautes ou de coquilles
- Relectures de *Merge Requests*
- Critiques et analyses
- Ajouts d'images libres de droits
- ...


## Comment contribuer ?

### Fork et Merge Request

1. **Forkez** le dépôt principal sur GitLab.

2. Clonez votre fork en local    :

   ```bash
   git clone https://moule.informatique.univ-paris-diderot.fr/nom/l2-conduite-projet-mini-projet-guide
   ```

3. Créez une branche dédiée à vos modifications :

   ```bash
   git checkout -b nom-de-votre-contribution
   ```
4. Après avoir apporté vos modifications, commitez-les avec un message clair et poussez votre branche sur votre fork.

5. Ouvrez une **Merge Request** vers la branche `main` du dépôt principal ou du [fork approprié]**ajouter la référence**.

### Choix du dépôt
> Consultez la liste des forks disponible dans la documentation du projet pour identifier le dépôt correspondant à votre contribution (ex : critiques, code, documentation).


## Règles d'écriture et de format

- **Style** : A compléter
- **Syntaxe** : Respectez la syntaxe **Markdown** et les conventions **Sphinx** pour la documentation.
- **Longueur des critiques** : Les contributions textuelles doivent comporter entre [x et y] **mots**.
- **Vérification** : Générez la documentation localement pour vérifier le rendu avant soumission :

  ```bash
  make html
  ```
   ou

   ```bash
   sphinx-build -b html source build/html
   ```

## Contraintes techniques

- **Images** :
  - **spécifier la licence** 
  - [**A compléter**]
- **Structure** : Respectez l'arborescence du projet et les noms de fichiers existants.

## Droits d'auteur et copyright

- En contribuant, vous acceptez que votre travail soit publié sous la licence du projet (**spécifier la licence du projet**).
- **Contenu externe** : Assurez-vous que tout matériel utilisé (textes, images, etc.) respecte les droits d'auteur. Citez toujours vos sources.
- [**à compléter**]
---
## Processus de relecture et validation

[**à compléter**]


## J'ai une question

[**à compléter**]