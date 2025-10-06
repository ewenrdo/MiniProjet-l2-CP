# Guide de contribution au projet « Mini-guide »

Avant de commencer, veuillez lire attentivement les consignes ci-dessous et consulter la [liste des forks officiels](https://moule.informatique.univ-paris-diderot.fr/jnarboux/l2-conduite-projet-mini-projet-guide/-/blob/main/Organisation/liste-des-forks.md?ref_type=heads) pour savoir où soumettre vos contributions en fonction de la catégorie concernée.


## Table des matières
- [Guide de contribution au projet « Mini-guide »](#guide-de-contribution-au-projet--mini-guide-)
  - [Table des matières](#table-des-matières)
  - [Types de contributions](#types-de-contributions)
  - [Comment contribuer ?](#comment-contribuer-)
    - [Fork et Merge Request](#fork-et-merge-request)
  - [Rédaction](#rédaction)
  - [Droits d'auteur et copyright](#droits-dauteur-et-copyright)
  - [Processus de relecture et validation](#processus-de-relecture-et-validation)
  - [J'ai une question](#jai-une-question)


## Types de contributions

Nous encourageons tous types de contributions, notamment :
- Corrections de fautes ou de coquilles
- Relectures de *Merge Requests*
- Critiques et analyses
- Ajouts d'images libres de droits


## Comment contribuer ?

### Fork et Merge Request

**Important**  
 > Consultez la [liste des forks](https://moule.informatique.univ-paris-diderot.fr/jnarboux/l2-conduite-projet-mini-projet-guide/-/blob/main/Organisation/liste-des-forks.md?ref_type=heads)  disponible dans la documentation du projet pour identifier le dépôt correspondant à votre contribution (ex : Films, Musiques, ...).


1. Forkez **le dépôt concerné par le thème** à propos duquel vous voulez contribuer sur GitLab via le bouton `Créer une bifurcation`.

2. Créez un ticket pour proposer votre suggestion, ou traitez un ticket existant.

2. Clonez votre fork en local :

   ```bash
   git clone https://moule.informatique.univ-paris-diderot.fr/nom/l2-conduite-projet-mini-projet-guide
   ```

3. Créez une branche dédiée à vos modifications :

   ```bash
   git checkout -b nom-de-votre-contribution
   ```

4. Après avoir apporté vos modifications, commitez-les avec un message clair et poussez votre branche sur votre fork.

5. Ouvrez une **Merge Request** vers la branche `main` du fork approprié (consultez la [liste des forks officiels](https://moule.informatique.univ-paris-diderot.fr/jnarboux/l2-conduite-projet-mini-projet-guide/-/blob/main/Organisation/liste-des-forks.md?ref_type=heads) pour identifier la référence) depuis la section `Requêtes de fusion`.


## Rédaction

Avant d'écrire vos critiques et articles, merci de vous référer [aux règles de contribution thématique](https://gitlab.informatique.univ-paris-diderot.fr/jnarboux/l2-conduite-projet-mini-projet-guide/-/tree/main/Organisation?ref_type=heads).

- **Syntaxe** : Respectez la syntaxe [Markdown](https://docs.github.com/fr/get-started/writing-on-github/getting-started-with-writing-and-formatting-on-github/basic-writing-and-formatting-syntax) et les conventions [Sphinx](https://www.sphinx-doc.org/fr/master/usage/restructuredtext/index.html) pour la documentation.

- **Vérification** : Générez la documentation localement pour vérifier le rendu avant soumission :

  ```bash
  make html
  ```
   ou

   ```bash
   sphinx-build -b html . _build/html
   ```
Votre contribution ne doit pas produire d'erreur ni de Warning.

> **NB**  
> Pour générer la documentation à l'aide de sphinx vous aurez impérativement besoin du paquet python `sphinx` !

   ```bash
   # Installer les dépendances sous Ubuntu/Debian
   sudo apt install python3-sphinx make
   ```

Après avoir généré la documentation localement, vous pouvez vous rendre dans le dossier `_build/html` et ouvrir le fichier `index.html`.

## Droits d'auteur et copyright

- En contribuant, vous acceptez que votre travail soit publié sous la licence [CC-BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/).
- **Contenu externe** : Assurez-vous que tout matériel utilisé (textes, images, etc.) respecte les droits d'auteur. Citez toujours vos sources et indiquez la licence correspondante.
- Les contributions ne respectant pas ces règles pourront être refusées.

## Processus de relecture et validation

Pour garantir la qualité et la cohérence des contributions, chaque **Merge Request (MR)** suit le processus suivant :

1. **Relecture initiale**
   - Dès qu’une MR est soumise, elle est assignée à un ou plusieurs relecteurs.
   - Les relecteurs vérifient :
     - La conformité avec les **règles d’écriture et de format** du thème (cf [règles de contribution thématique](https://gitlab.informatique.univ-paris-diderot.fr/jnarboux/l2-conduite-projet-mini-projet-guide/-/tree/main/Organisation?ref_type=heads)).
     - L’exactitude des **informations et contenus techniques**.
     - La qualité et la pertinence des **images, illustrations ou exemples** ajoutés.

2. **Critères d’approbation**

   Une MR ne peut être fusionnée que si :
   - Tous les relecteurs ont approuvé la MR.
   - La MR passe les tests d'intégration (ne produit ni erreur ni warning).
   - Les modifications respectent les **contraintes techniques** et les **standards du projet**.
   - Les éventuels **commentaires ou demandes de modification** ont été pris en compte et corrigés.

3. **Fusion (merge)**
    - Une fois approuvée, la MR peut être fusionnée dans la branche `main` du fork approprié.
    - La personne qui fusionne la MR doit vérifier que **tous les tests ou vérifications locales passent** avant de finaliser le merge.

4. **Délais de relecture**
    - Chaque MR doit idéalement être revue dans un délai de **48 heures** après sa soumission.
    - Les contributions urgentes ou critiques peuvent bénéficier d’un traitement accéléré.

5. **Communication**
    - Les relecteurs doivent **laisser des commentaires constructifs** et clairs.
    - En cas de désaccord, une **discussion sur la MR** permet de trouver un consensus avant la fusion.

```
MR soumise → Relecteur assigné → Relecture & commentaires
            ↓
       Validée ?
         ↙      ↘
    Non        Oui
Commentaires  Merge dans main
```

## J'ai une question

Si vous avez une question, vérifiez d’abord que la réponse ne se trouve pas dans le [README.md](/README.md), la documentation du projet, ou dans un ticket.

Si vous n'avez pas de réponse à votre question, ouvrez un ticket sur le dépôt ou fork concerné en décrivant clairement votre problème ou demande.

N’hésitez pas à participer aux discussions pour clarifier ou enrichir les réponses.
