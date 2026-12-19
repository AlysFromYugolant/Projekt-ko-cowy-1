import argparse
import sys
from Bio import Phylo
import matplotlib as plt

def hello(name: str) -> str:
    return f"hi {name}"

def wczytaj_drzewo_plik(plik):
    drzewo = Phylo.read(plik, "newick")
    return drzewo

def wczytaj_drzewo_str(str):
        pass
    # return drzewo

def parsuj_drzewo_manualne(drzewo):
    pass

def parsuj_drzewo_kradzione(drzewo):
    pass

def rysuj_drzewo_manualne(drzewo):
    pass

def rysuj_drzewo_kradzione(drzewo):
    Phylo.draw(drzewo)

def zapisz_drzewo_do_pliku(drzewo, nazwa_pliku):
    """
    Zapisuje drzewo do pliku o podanej nazwie; 
    Jeśli nazwy nie podano - wypluwa drzewo na standardowe wyjście
    """
    Phylo.write(drzewo, nazwa_pliku, "txt")

def drzewo_na_std_out(drzewo):
    Phylo.draw_ascii(drzewo)


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("-f", default=None, help="file to be read")
    parser.add_argument("-t", default=None, help="tree in string to be read")
    parser.add_argument("-o", default=None, help="stara etykieta do zmiany")
    parser.add_argument("-n", default=None, help="nowa etykieta do zmiany")
    parser.add_argument("-output", default=None, help="file to save result")

    args = parser.parse_args()

    if args.f:
        drzewo = wczytaj_drzewo_plik(args.f)
    else:
        drzewo = wczytaj_drzewo_str(args.t)
    if args.output:
        zapisz_drzewo_do_pliku(drzewo, args.nazwa_pliku)
    else:
        drzewo_na_std_out(drzewo)


if __name__ == "__main__":
    main()