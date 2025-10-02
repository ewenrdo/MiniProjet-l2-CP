import os

dirs = ["Action", "Documentaire", "Horreur", "Romance",
        "Comédie", "Drame", "Policier", "Science-Fiction", "Thriller"]

PLACEHOLDER_NAME = "_placeholder.rst"

for d in dirs:
    os.makedirs(d, exist_ok=True)

    path_index = os.path.join(d, "index.rst")
    with open(path_index, "w", encoding="utf-8") as f:
        f.write(f"{d}\n")
        f.write("=" * len(d) + "\n\n")
        
        f.write(".. toctree::\n")
        f.write("    :maxdepth: 2\n")
        f.write("    :glob:\n\n")
        f.write("    *\n")
        
    print(f"Created {path_index}")

    path_placeholder = os.path.join(d, PLACEHOLDER_NAME)
    with open(path_placeholder, "w", encoding="utf-8") as f:
        pass
        
    print(f"Created placeholder {path_placeholder}")

