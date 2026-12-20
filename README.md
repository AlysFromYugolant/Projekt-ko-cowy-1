Praca z drzewami filogenetycznymi (Newick) — Część I

Program w Pythonie do wczytywania drzew filogenetycznych w formacie Newick, opcjonalnej zmiany etykiety liścia oraz wypisywania lub zapisywania wizualizacji.

Struktura projektu

moj_skrypt/drzewo.py — własna struktura drzewa (Węzeł), ręczny parser Newick (parsuj_drzewo_manualne), zmiana etykiety liścia (zmień_nazwę_liścia) oraz zamiana drzewa z powrotem na Newick (drzewo_na_newick).

moj_skrypt/moj_skrypt.py — obsługa CLI (argparse), wejście -t / -f, integracja z Bio.Phylo, zmiana etykiety oraz wypisywanie/zapisywanie wyniku.

README.md — ten plik.

Instalacja

pip install biopython


Uruchamianie

Uruchamiaj z folderu moj_skrypt:

python moj_skrypt.py -t "((a,c),b);"
python moj_skrypt.py -f in.txt
python moj_skrypt.py -f in.txt -o a -n z


Zasady:

Podaj dokładnie jedno źródło: -t albo -f.

Opcje -o oraz -n muszą wystąpić razem.

Wejście to jedno drzewo Newick zakończone ; (bez etykiet węzłów wewnętrznych i długości krawędzi).

Zapisywanie do pliku (--output)

Bez --output: wizualizacja ASCII (Bio.Phylo.draw_ascii) oraz zapis Newick wypisywane są na stdout.

Z --output <plik>: program otwiera wskazany plik w kodowaniu UTF-8 i zapisuje do niego wizualizację ASCII za pomocą Bio.Phylo.draw_ascii(drzewo_bio, file=f). Plik ma postać zwykłego tekstu (ASCII art) i można nadać mu dowolną nazwę/rozszerzenie, np. out.txt.

python moj_skrypt.py -f in.txt --output out.txt
python moj_skrypt.py -t "((a,c),b);" -o a -n z --output out.txt


Dwa sposoby parsowania

Własny parser (drzewo.py) — buduje drzewo z obiektów Węzeł, udostępnia liście przez liście(), zmienia nazwy liści i odtwarza napis Newick.

Biopython (Bio.Phylo) — wczytuje drzewo przez Phylo.read(..., "newick"), modyfikuje terminale (get_terminals()) i generuje rysunek ASCII.