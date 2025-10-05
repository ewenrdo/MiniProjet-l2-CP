import java.io.*;
import java.util.Arrays;

public class GenerateIndex {

    public static void main(String[] args) throws IOException {
        File base = new File(".");
        String[] genres = base.list((current, name) -> new File(current, name).isDirectory());
        if (genres == null) return;
        Arrays.sort(genres, String.CASE_INSENSITIVE_ORDER);

        File indexFile = new File("." + "/Livres.rst");
        try (BufferedWriter writer = new BufferedWriter(new FileWriter(indexFile))) {
            writer.write("""
                .. _livres_main:

                Livres
                ======

                Cette section présente des suggestions de livres, classées par genre.
                Chaque livre est accompagné d'une brève description.
                
                .. toctree::
                   :caption: Contenu:
                   :maxdepth: 2

                """);

            for (String genre : genres) {
                File genreDir = new File(".", genre);
                String[] books = genreDir.list((dir, name) -> name.endsWith(".rst") && !name.equals("Livres.rst"));
                if (books == null) continue;
                Arrays.sort(books, String.CASE_INSENSITIVE_ORDER);

                for (String book : books) {
                    String bookName = book.replace(".rst", "");
                    writer.write("   " + genre + "/" + bookName + "\n");
                }
            }
            writer.write("   exemple");
        }

        System.out.println("Index généré avec succès !");
    }
}