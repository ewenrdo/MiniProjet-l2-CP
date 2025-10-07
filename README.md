# Guide du Mini-Projet

## Statut du projet
![Pipeline status](https://moule.informatique.univ-paris-diderot.fr/jnarboux/l2-conduite-projet-mini-projet-guide/badges/main/pipeline.svg)

Version actuelle du guide:
[pdf](https://moule.informatique.univ-paris-diderot.fr/jnarboux/l2-conduite-projet-mini-projet-guide/-/jobs/artifacts/main/browse?job=compile_pdf_and_store_pdf)


## Liste des sections

Pour consulter la liste complète des sections et forks du projet, rendez-vous sur :
[Liste des forks](https://moule.informatique.univ-paris-diderot.fr/jnarboux/l2-conduite-projet-mini-projet-guide/-/blob/main/Organisation/liste-des-forks.md?ref_type=heads)

## Comment contribuer à un fork ?

Pour savoir comment contribuer à un fork en particulier, référez vous aux fichiers `contribuer-...` du dossier [Organisation](/Organisation). Il faut aussi lire le [CONTRIBUTING.md](/CONTRIBUTING.md).

## Générer la documentation localement

1. Installer Sphinx :

```bash
pip install sphinx
```

ou

```bash
sudo apt install python3 python3-sphinx make
```

2. Compiler la documentation HTML :

```bash
make html
```

3. Ouvrir le fichier `_build/html/index.html` dans un navigateur

> [!TIP]
> Pour compiler en direct les fichiers `.rst` et observer vos changements en temps réel, vous pouvez utliliser la commande :
> ```bash
> make livehtml
> ```
> et accéder au serveur local dans un navigateur à l'adresse http://127.0.0.1:8000.
>
>> [!IMPORTANT]
>> **Vous aurez besoin d'installer `sphinx-autobuild`.**