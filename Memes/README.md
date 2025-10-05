# 🔥 Bienvenue dans la section Memes ! 🔥

## Comment ajouter mon meme ? 🤔

1. Tout d'abord lisez les règles de [contribution](https://moule.informatique.univ-paris-diderot.fr/jnarboux/l2-conduite-projet-mini-projet-guide/-/blob/main/CONTRIBUTING.md?ref_type=heads).
2. Pour soumettre votre idée, créez un ticket avec le label "Proposition Meme", mettez en titre le thème/type/personnalité (de sorte à ce qu'on puisse la reconnaître), et écrivez le motif de votre choix.
3. Si un **maintainer** valide l'idée, c'est parti pour appliquer l'idée sur votre fork puis faire la MR (Merge Request). 

Un fichier 'exemple.rst' est présent dans ce répertoire pour vous fournir la mise en forme correcte pour votre fichier '.rst'. Vous n'aurez qu'à copier-coller tout le contenu puis supprimer les commentaires (il faut les lire avant!).


> [!CAUTION]
> Vous devez créer le ticket et soumettre votre Merge Request sur le fork [Memes](https://moule.informatique.univ-paris-diderot.fr/daimi/l-2-conduite-projet-memes), n'envoyez pas vos MR sur le dépôt upstream !!! \
> Lisez bien le règlement ci-dessous pour éviter un refus de votre ticket

Pensez bien à ajouter votre proposition dans la catégorie correspondante du dossier `Memes/`. Vous pouvez avoir un meme ou plusieurs par fichier (si leur thème est assez similaire), l'organisation exacte du fork sera discutée sur [ce ticket](https://moule.informatique.univ-paris-diderot.fr/daimi/l-2-conduite-projet-memes/-/issues/1).



## 📜 Réglements du fork  

- Ne PAS ajouter de memes : racistes, très vulgaires, dont le seul but est d'offenser un groupe minoritaire, etc. (Le ticket sera refusé catégoriquement)
- Les noms des fichiers doivent être entièrement en **MINUSCULES**, les espaces doivent être remplacés par des **"-"**.
- Si vous êtes développeur/maintainer, utilisez aussi une copie du fork pour vos modifications accompagnée d'une MR (pas de push sur la branche main).
- Ajoutez des memes drôles, les flops ne seront pas tolérés ⛔

## Attention: anti-crash

1. N'ajoutez pas d'émojis dans votre fichier '.rst', cela va causer un échec du pipeline (et vous retarder 40 min de plus pour le faire réexécuter)
2. Mettez autant de "=" sous le titre que le nombre de caractères du titre 