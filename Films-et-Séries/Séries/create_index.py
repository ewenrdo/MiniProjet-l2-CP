import os

dirs = ["Action", "Documentaire", "Horreur", "Romance",
        "Comédie", "Drame", "Policier", "Science-Fiction", "Thriller"]

for d in dirs:
    path = os.path.join(d, "index.rst")
    os.makedirs(d, exist_ok=True)  # 如果目录不存在就创建
    with open(path, "w", encoding="utf-8") as f:
        f.write(f"{d}\n")
        f.write("="*len(d) + "\n\n")
        f.write(".. toctree::\n")
        f.write("   :maxdepth: 2\n")
        f.write("   :glob:\n\n")
        f.write("   *\n")
    print(f"Created {path}")
