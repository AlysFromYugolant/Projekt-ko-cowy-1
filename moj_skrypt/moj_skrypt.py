import argparse
import sys
from Bio import Phylo
import io
  
import drzewo

def hello(name: str) -> str:
    return f"hi {name}"

def wczytaj_drzewo_plik(plik):
    drzewo = Phylo.read(plik, "newick")
    return drzewo

def zmien_nazwe_liscia_phylo(drzewo_bio, stara, nowa):
    for terminal in drzewo_bio.get_terminals():
        if terminal.name == stara:
            terminal.name = nowa

def wczytaj_drzewo_str(tekst):
    return Phylo.read(io.StringIO(tekst), "newick")

def rysuj_drzewo_kradzione(drzewo):
    Phylo.draw(drzewo)

def zapisz_drzewo_do_pliku(drzewo_bio, nazwa_pliku):
    with open(nazwa_pliku, "w", encoding="utf-8") as f:
        Phylo.draw_ascii(drzewo_bio, file=f)

def drzewo_na_std_out(drzewo):
    Phylo.draw_ascii(drzewo)


def main() -> None:
    parser = argparse.ArgumentParser()
    zrodlo = parser.add_mutually_exclusive_group(required=True)
    zrodlo.add_argument("-f", default=None, help="file to be read")
    zrodlo.add_argument("-t", default=None, help="tree in string to be read")
    parser.add_argument("-o", default=None, help="stara etykieta do zmiany")
    parser.add_argument("-n", default=None, help="nowa etykieta do zmiany")
    parser.add_argument("--output", default=None, help="file to save result")

    args = parser.parse_args()
    
    if (args.o is None) ^ (args.n is None):
            parser.error("Opcje -o oraz -n muszą być podane razem.")

    if args.f:
        with open(args.f, "r", encoding="utf-8") as f:
            tekst = f.read().strip()
        drzewo_bio = wczytaj_drzewo_plik(args.f)
    else:
        tekst = args.t.strip()
        drzewo_bio = wczytaj_drzewo_str(tekst)

    korzen_manualny = drzewo.parsuj_drzewo_manualne(tekst)

    if args.o is not None and args.n is not None:
        drzewo.zmień_nazwę_liścia(korzen_manualny, args.o, args.n)
        zmien_nazwe_liscia_phylo(drzewo_bio, args.o, args.n)

    if args.output:
        zapisz_drzewo_do_pliku(drzewo_bio, args.output)
    else:
        drzewo_na_std_out(drzewo_bio)


if __name__ == "__main__":
    main()