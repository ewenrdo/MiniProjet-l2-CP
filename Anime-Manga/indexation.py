#!/usr/bin/env python3
"""
Script d'automatisation pour mettre à jour les toctree Sphinx
Met à jour récursivement les fichiers index .rst lorsqu'une nouvelle contribution est ajoutée
"""

import os
import argparse
from pathlib import Path


def get_index_filename(directory):
    """Retourne le nom du fichier index pour un répertoire"""
    dir_path = Path(directory)
    dir_name = dir_path.name

    # Handle edge cases where directory name might be empty or root
    if not dir_name or dir_name == "." or dir_name == "":
        dir_name = "index"

    return dir_path / f"{dir_name}.rst"


def rst_files_in_directory(directory):
    """Retourne tous les fichiers .rst dans un répertoire (sauf l'index)"""
    rst_files = []
    index_file = get_index_filename(directory)

    for item in Path(directory).iterdir():
        if item.is_file() and item.suffix == ".rst":
            # Exclure le fichier index du répertoire
            if item != index_file:
                rst_files.append(item)
    return sorted(rst_files)


def is_entry_already_in_index(index_file, entry_name):
    """Vérifie si une entrée est déjà présente dans le fichier index"""
    if not index_file.exists():
        return False

    with open(index_file, "r", encoding="utf-8") as f:
        content = f.read()

    # Normalize the entry name for comparison
    normalized_entry = entry_name.strip()

    lines = content.split("\n")
    in_toctree = False

    for line in lines:
        stripped_line = line.strip()

        if stripped_line.startswith(".. toctree::"):
            in_toctree = True
            continue

        if in_toctree:
            if not stripped_line:
                # Empty line might end the toctree, but could also be within it
                continue
            elif stripped_line.startswith(":"):
                # This is a toctree option, skip
                continue
            elif not line.startswith((" ", "\t")) and stripped_line:
                # Line without indentation ends the toctree
                in_toctree = False
                continue
            else:
                # This is a toctree entry
                entry = stripped_line
                # Remove common indentation
                for prefix in ["   ", "  ", "\t"]:
                    if entry.startswith(prefix):
                        entry = entry[len(prefix) :]

                if entry == normalized_entry:
                    return True

    return False


def is_directory_already_in_parent_index(directory):
    """Vérifie si un répertoire est déjà référencé dans l'index du parent"""
    parent_dir = Path(directory).parent

    # S'arrêter si on est à la racine du projet
    if parent_dir == Path(directory):
        return True

    parent_index = get_index_filename(parent_dir)
    current_dir_name = Path(directory).name
    entry_name = f"{current_dir_name}/{current_dir_name}"

    return is_entry_already_in_index(parent_index, entry_name)


def create_index_file(directory):
    """Crée un nouveau fichier index pour un répertoire"""
    index_file = get_index_filename(directory)

    # Vérifier si le fichier index existe déjà
    if index_file.exists():
        print(f"ℹ️  Fichier index existe déjà : {index_file}")
        return index_file

    # Trouver tous les fichiers .rst dans ce dossier (sauf l'index)
    rst_files = rst_files_in_directory(directory)

    # Contenu du fichier index
    dir_name = Path(directory).name
    if not dir_name or dir_name == ".":
        dir_name = "Documentation"

    content = [
        f"{dir_name}",
        "=" * len(dir_name),
        "",
        ".. toctree::",
        "   :maxdepth: 1",
        "   :caption: Contenu:",
        "",
    ]

    # Ajouter chaque fichier au toctree (sans extension .rst)
    for rst_file in rst_files:
        content.append(f"   {rst_file.stem}")

    content.append("")  # Ligne vide à la fin

    # Écrire le fichier
    with open(index_file, "w", encoding="utf-8") as f:
        f.write("\n".join(content))

    print(f"✅ Fichier index créé : {index_file}")
    return index_file


def parse_existing_toctree_entries(content):
    """Parse le contenu pour extraire les entrées existantes du toctree"""
    lines = content.split("\n")
    existing_entries = set()
    in_toctree = False

    for line in lines:
        stripped_line = line.strip()

        if stripped_line.startswith(".. toctree::"):
            in_toctree = True
            continue

        if in_toctree:
            if not stripped_line:
                # Empty line - continue parsing (might be within toctree)
                continue
            elif stripped_line.startswith(":"):
                # Option line - skip
                continue
            elif line.startswith((" ", "\t")) and stripped_line:
                # This is a toctree entry
                entry = stripped_line
                # Remove common indentation
                for prefix in ["   ", "  ", "\t"]:
                    if entry.startswith(prefix):
                        entry = entry[len(prefix) :]
                existing_entries.add(entry)
            elif not line.startswith((" ", "\t")) and stripped_line:
                # Line without indentation ends the toctree
                break

    return existing_entries


def update_index_file(directory, new_file_path=None):
    """Met à jour un fichier index existant avec les nouveaux fichiers"""
    index_file = get_index_filename(directory)
    
    if not index_file.exists():
        print(f"❌ Fichier index non trouvé : {index_file}")
        return None
    
    # Lire le contenu actuel
    with open(index_file, 'r', encoding='utf-8') as f:
        content = f.read()
    
    # Parse existing toctree entries
    existing_entries = parse_existing_toctree_entries(content)
    
    # Trouver tous les fichiers .rst actuels dans le dossier
    current_rst_files = {f.stem for f in rst_files_in_directory(directory)}
    
    # Identifier les nouveaux fichiers qui ne sont pas déjà dans le toctree
    new_files = current_rst_files - existing_entries
    
    if not new_files:
        print(f"ℹ️  Aucun nouveau fichier à ajouter pour : {index_file}")
        return index_file
    
    # Reconstruire le contenu du fichier en ajoutant les nouveaux fichiers à la fin du toctree
    lines = content.split('\n')
    new_lines = []
    in_toctree = False
    toctree_updated = False
    toctree_entries_started = False
    
    for i, line in enumerate(lines):
        stripped_line = line.strip()
        
        if stripped_line.startswith('.. toctree::'):
            in_toctree = True
            new_lines.append(line)
        elif in_toctree and not toctree_updated:
            if stripped_line.startswith(':'):
                # Option du toctree - la conserver
                new_lines.append(line)
            elif line.startswith((' ', '\t')) and stripped_line:
                # Entrée existante du toctree - la conserver
                new_lines.append(line)
                toctree_entries_started = True
            elif not stripped_line and toctree_entries_started:
                # Ligne vide après le début des entrées - c'est ici que nous ajouterons les nouveaux fichiers
                # D'abord, ajouter les nouveaux fichiers triés
                for new_file in sorted(new_files):
                    new_lines.append(f"   {new_file}")
                    print(f"✅ Fichier ajouté à l'index : {new_file}")
                toctree_updated = True
                new_lines.append(line)
            elif not stripped_line:
                # Ligne vide dans les options - continuer
                new_lines.append(line)
            else:
                # Sortie du toctree - ajouter les nouveaux fichiers avant de sortir
                for new_file in sorted(new_files):
                    new_lines.append(f"   {new_file}")
                    print(f"✅ Fichier ajouté à l'index : {new_file}")
                toctree_updated = True
                new_lines.append(line)
                in_toctree = False
        else:
            new_lines.append(line)
    
    # Si nous n'avons pas encore ajouté les nouveaux fichiers et que nous sommes à la fin
    if not toctree_updated and in_toctree:
        # Ajouter à la fin du toctree
        for new_file in sorted(new_files):
            new_lines.append(f"   {new_file}")
            print(f"✅ Fichier ajouté à l'index : {new_file}")
        toctree_updated = True
    
    # Écrire le nouveau contenu
    with open(index_file, 'w', encoding='utf-8') as f:
        f.write('\n'.join(new_lines))
    
    print(f"✅ Index mis à jour : {index_file}")
    return index_file

def ensure_parent_references(directory):
    """S'assure que le répertoire est référencé dans l'index du parent"""
    parent_dir = Path(directory).parent
    
    # S'arrêter si on est à la racine du projet
    if parent_dir == Path(directory) or parent_dir == Path('.'):
        print(f"ℹ️  Répertoire racine atteint, arrêt : {directory}")
        return
    
    parent_index = get_index_filename(parent_dir)
    
    # Si le parent n'a pas d'index, le créer d'abord
    if not parent_index.exists():
        parent_index = create_index_file(parent_dir)
    
    current_dir_name = Path(directory).name
    entry_name = f"{current_dir_name}/{current_dir_name}"
    
    # Vérifier si le répertoire est déjà référencé
    if is_entry_already_in_index(parent_index, entry_name):
        print(f"ℹ️  Répertoire déjà référencé dans l'index parent : {entry_name}")
        return
    
    # Ajouter la référence au répertoire dans l'index du parent
    with open(parent_index, 'r', encoding='utf-8') as f:
        parent_content = f.read()
    
    lines = parent_content.split('\n')
    new_lines = []
    in_toctree = False
    toctree_updated = False
    toctree_entries_started = False
    
    for i, line in enumerate(lines):
        stripped_line = line.strip()
        
        if stripped_line.startswith('.. toctree::'):
            in_toctree = True
            new_lines.append(line)
        elif in_toctree and not toctree_updated:
            if stripped_line.startswith(':'):
                # Option toctree
                new_lines.append(line)
            elif line.startswith((' ', '\t')) and stripped_line:
                # Entrée existante
                new_lines.append(line)
                toctree_entries_started = True
            elif not stripped_line and toctree_entries_started:
                # Ligne vide après le début des entrées - bon endroit pour ajouter
                new_lines.append(f"   {entry_name}")
                toctree_updated = True
                print(f"✅ Référence au répertoire ajoutée : {entry_name}")
                new_lines.append(line)
            elif not stripped_line:
                # Ligne vide dans les options - continuer
                new_lines.append(line)
            else:
                # Sortie du toctree - ajouter avant de sortir
                new_lines.append(f"   {entry_name}")
                toctree_updated = True
                print(f"✅ Référence au répertoire ajoutée : {entry_name}")
                new_lines.append(line)
                in_toctree = False
        else:
            new_lines.append(line)
    
    # Si nous n'avons pas encore ajouté la référence et que nous sommes à la fin
    if not toctree_updated and in_toctree:
        # Ajouter à la fin du toctree
        new_lines.append(f"   {entry_name}")
        toctree_updated = True
        print(f"✅ Référence au répertoire ajoutée : {entry_name}")
    
    # Écrire le nouveau contenu
    if toctree_updated:
        with open(parent_index, 'w', encoding='utf-8') as f:
            f.write('\n'.join(new_lines))
        print(f"✅ Référence ajoutée dans l'index parent : {parent_index}")
    else:
        print(f"❌ Impossible d'ajouter la référence dans l'index parent : {parent_index}")


def handle_new_rst_file(file_path):
    """Traite l'ajout d'un nouveau fichier .rst"""
    file_path = Path(file_path)
    directory = file_path.parent

    print(f"🔄 Traitement du nouveau fichier : {file_path}")

    # Vérifier si le fichier est déjà dans l'index de son répertoire
    index_file = get_index_filename(directory)
    if index_file.exists() and is_entry_already_in_index(index_file, file_path.stem):
        print(f"ℹ️  Fichier déjà présent dans l'index : {file_path.stem}")
        return

    # Cas A: Fichier ajouté dans un répertoire
    if index_file.exists():
        # A1: Le répertoire a déjà un fichier index - le mettre à jour
        update_index_file(directory)
    else:
        # A2: Le répertoire n'a pas de fichier index - le créer
        create_index_file(directory)
        # S'assurer que le répertoire est référencé dans le parent
        ensure_parent_references(directory)

    # Remonter récursivement pour s'assurer que tous les parents référencent correctement
    # MAIS s'arrêter avant la racine du projet
    current_dir = directory
    while current_dir != current_dir.parent:
        # Ne pas traiter la racine du projet
        if current_dir.parent == current_dir or len(current_dir.parts) <= 1:
            break

        ensure_parent_references(current_dir)
        current_dir = current_dir.parent


def handle_new_directory(directory_path):
    """Traite l'ajout d'un nouveau répertoire"""
    directory_path = Path(directory_path)

    print(f"🔄 Traitement du nouveau répertoire : {directory_path}")

    # Vérifier si le répertoire est déjà référencé dans le parent
    if is_directory_already_in_parent_index(directory_path):
        print(
            f"ℹ️  Répertoire déjà référencé dans l'index parent : {directory_path.name}"
        )
        return

    # Cas B: Nouveau répertoire ajouté
    # B1: Créer le fichier index pour le nouveau répertoire
    create_index_file(directory_path)

    # B2: S'assurer que le répertoire est référencé dans l'index du parent
    ensure_parent_references(directory_path)


def main():
    parser = argparse.ArgumentParser(description="Automate Sphinx toctree updates")
    parser.add_argument(
        "path", help="Chemin du nouveau fichier .rst ou répertoire à traiter"
    )

    args = parser.parse_args()

    path = Path(args.path)

    if not path.exists():
        print(f"❌ Chemin non trouvé : {path}")
        return

    if path.is_file() and path.suffix == ".rst":
        # Cas A: Nouveau fichier .rst
        handle_new_rst_file(path)
    elif path.is_dir():
        # Cas B: Nouveau répertoire
        handle_new_directory(path)
    else:
        print("❌ Chemin invalide. Doit être un fichier .rst ou un répertoire.")


if __name__ == "__main__":
    main()
