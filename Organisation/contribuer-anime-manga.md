# Guide de Contribution : Anime & Manga

Bienvenue dans l'espace dédié aux passionnés d'anime et de manga !  
Ici, vous pouvez partager vos coups de cœur avec la communauté en suivant un processus simple.

---

## Étapes pour contribuer

| Étape | Action | Détails |
|-------|--------|---------|
| 1 | **Créer un ticket** | Proposez un anime/manga via l'onglet `Tickets` avec le label **Proposition Anime/Manga**.<br>Vérifiez avant qu'il n'existe pas déjà. |
| 2 | **Attendre la validation** | L'équipe de modération passe en revue votre idée et vous donne le feu vert. |
| 3 | **Préparer votre fiche** | Rédigez un fichier `.rst` en suivant le format proposé (voir plus bas). |
| 4 | **Ouvrir une branche** | Créez une branche au nom de votre œuvre, puis ajoutez-y votre fiche. |
| 5 | **Merge Request** | Soumettez une MR pour fusionner votre travail sur `main`. |

> Important : Toutes les MR doivent être faites sur le **fork Anime/Manga**, jamais sur le dépôt upstream.

---

## Format de votre fiche

Utilisez ce modèle Markdown (copiez-collez puis remplissez) :

```markdown
Titre de l'Œuvre
================

© [Année] [Auteur/Créateur] / [Studio/Maison d'édition]

**Genre/Thème :** Shonen, Shojo, Seinen, Isekai...
**Date de publication :** JJ/MM/AAAA  
**Épisodes/Chapitres :** Nombre total  
**Auteur/Réalisateur :** Nom du créateur  
**Ma note :** X/5

Synopsis
--------

Résumé court et accrocheur (3 à 5 lignes maximum) décrivant l'histoire principale sans spoilers.

Mon avis
--------

Points forts :

- Premier point fort important
- Deuxième point fort notable  
- Troisième élément apprécié

Points faibles :

- Premier défaut ou limitation
- Deuxième aspect perfectible

Public conseillé
----------------

Si vous avez aimé [Titre d'anime/manga similaire], vous adorerez [Titre de cette œuvre] !

Références
----------

- `Fiche MyAnimeList <https://myanimelist.net/>`_
- `Fiche Anime-Planet <https://www.anime-planet.com/>`_

Signé
-----

Votre Prénom/Pseudo
```

---

## Où ranger votre contribution ?

- `Anime-Manga/Shonen/`
- `Anime-Manga/Shojo/`
- `Anime-Manga/Seinen/`
- ...

Choisissez le dossier correspondant au genre principal de l'œuvre.  
Si elle mélange plusieurs genres, sélectionnez celui qui vous semble le plus représentatif.

---

## Organisation des fichiers .rst

Lorsque vous ajoutez une nouvelle contribution, suivez ces règles d'organisation :

### Si vous ajoutez un Anime/Manga existant dans une catégorie

Ajoutez votre fiche au fichier `.rst` qui porte le nom de la catégorie.  
Par exemple, pour un shonen, ajoutez votre contenu dans `Shonen.rst`.

### Si vous créez une nouvelle catégorie

1. Créez un fichier `.rst` portant le nom de la nouvelle catégorie
2. Remontez récursivement l'arborescence et mettez à jour les fichiers `.rst` parents pour référencer votre nouvelle catégorie
3. Consultez les fichiers `.rst` existants pour vous orienter sur la structure et le format à respecter

---

## Exemple rempli

```markdown
My Hero Academia
================

© 2014 Kōhei Horikoshi / Bones

**Genre/Thème :** Shonen, Super-héros, Action, School Life
**Date de publication :** 03/04/2016  
**Épisodes :** 138 + films  
**Auteur/Réalisateur :** Kōhei Horikoshi  
**Ma note :** 4.5/5

Synopsis
--------

Dans un monde où 80% de la population possède un super-pouvoir, Izuku Midoriya fait partie des 20% sans pouvoir.
Son rêve de devenir un héros comme son idole All Might semble impossible, jusqu'au jour où le plus grand héros du monde
lui choisit comme successeur et lui transmet son pouvoir légendaire.

Mon avis
--------

Points forts :

- Développement des personnages exceptionnel
- Système de pouvoirs cohérent et créatif
- Équilibre parfait entre action et développement
- Animation de qualité constante

Points faibles :

- Certains arcs répétitifs
- Rythme parfois inégal

Public conseillé
----------------

Si vous avez aimé Naruto ou One Piece, vous adorerez My Hero Academia !

Références
----------

- `Fiche MyAnimeList <https://myanimelist.net/anime/31964/Boku_no_Hero_Academia>`_
- `Fiche Anime-Planet <https://www.anime-planet.com/anime/my-hero-academia>`_

Signé
-----

All Might Fan
```

---

## À éviter :

- Utiliser des émojis (⭐) — utiliser ★ à la place  
- Images avec droits d'auteur  
- Caractères Unicode spéciaux  
- Fichiers manquants
