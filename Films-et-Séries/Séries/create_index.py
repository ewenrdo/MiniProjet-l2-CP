import os
import glob # Nécessaire pour rechercher des fichiers

# Définition des répertoires pour lesquels créer des index
dirs = ["Action", "Documentaire", "Horreur", "Romance",
        "Comédie", "Drame", "Policier", "Science-Fiction", "Thriller"]

for d in dirs:
    # 1. Créer le répertoire s'il n'existe pas
    os.makedirs(d, exist_ok=True)

    path_index = os.path.join(d, "index.rst")
    
    # 2. Vérifier si des fichiers .rst autres que 'index.rst' existent déjà
    # Cette vérification est la clé de la logique conditionnelle.
    # Nous utilisons glob pour trouver tous les .rst, puis nous filtrons 'index.rst' lui-même.
    other_rst_files = [
        f for f in glob.glob(os.path.join(d, '*.rst')) 
        if os.path.basename(f) != 'index.rst'
    ]
    
    # Déterminer si le répertoire contient du contenu réel (fichiers .rst)
    has_content = len(other_rst_files) > 0 

    # 3. Écrire le fichier index.rst
    with open(path_index, "w", encoding="utf-8") as f:
        # Écrire le titre (toujours nécessaire)
        f.write(f"{d}\n")
        f.write("=" * len(d) + "\n\n")

        if has_content:
            # SI le répertoire a du contenu, inclure la toctree avec le glob *
            f.write(".. toctree::\n")
            f.write("    :maxdepth: 2\n")
            f.write("    :glob:\n\n")
            f.write("    *\n")
        else:
            # SINON, omettre la toctree pour éviter l'avertissement 'didn't match any documents'
            # On peut ajouter un commentaire de construction ou un message d'information
            f.write(".. Ce répertoire est vide. Ajoutez des documents .rst pour la toctree.\n")

    print(f"Créé {path_index}. toctree incluse : {has_content}")
