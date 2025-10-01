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
# Titre de l'œuvre
**Genre/Thème** : Shonen, Shojo, Seinen, Isekai...  
**Date de publication** : AAAA-MM-JJ  
**Épisodes/Chapitres** : Nombre total  
**Auteur/Réalisateur** : Nom du créateur  

---

## ★ Ma note
Exemple : 4.5 / 5  

---

## Synopsis
> Résumé court et accrocheur (3 à 5 lignes max)

---

## Mon avis
- Points forts  
- Points faibles  
- Pourquoi je le recommande

---

## Public conseillé
Exemple : "Si vous avez aimé Naruto, vous adorerez My Hero Academia !"

---

## Références
- [Lien MyAnimeList](https://myanimelist.net/)
- [Anime-Planet](https://www.anime-planet.com/)

---

Signé : Votre prénom/pseudo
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
# Fullmetal Alchemist: Brotherhood
**Genre/Thème** : Shonen, Fantasy  
**Date de publication** : 2009  
**Épisodes/Chapitres** : 64 épisodes  
**Auteur/Réalisateur** : Hiromu Arakawa / Yasuhiro Irie  

---

## ★ Ma note
5 / 5  

---

## Synopsis
Deux frères alchimistes tentent de restaurer leur corps après une expérience interdite.  
Ils découvrent alors un complot menaçant l'humanité tout entière.  

---

## Mon avis
- Narration parfaitement maîtrisée  
- Personnages attachants et profonds  
- Quelques épisodes de transition plus lents  
- Un incontournable pour découvrir l'anime moderne  

---

## Public conseillé
Si vous avez aimé Naruto ou Hunter x Hunter, vous adorerez FMA:B !

---

## Références
- [MyAnimeList](https://myanimelist.net/anime/5114/Fullmetal_Alchemist__Brotherhood)

---

Signé : Alice
```

---

## À éviter :

- Utiliser des émojis (⭐) — utiliser ★ à la place  
- Images avec droits d'auteur  
- Caractères Unicode spéciaux  
- Fichiers manquants
