import argparse
import sys
from Bio import Phylo
import matplotlib as plt

def hello(name: str) -> str:
    return f"hi {name}"

def wczytaj_drzewo(plik):
    if plik:
        drzewo = Phylo.read(plik, "newick")
    return(drzewo) 


def parsuj_drzewo_manualne(drzewo):
    pass

def parsuj_drzewo_kradzione(drzewo):
    pass

def rysuj_drzewo_manualne(drzewo):
    pass

def rysuj_drzewo_kradzione(drzewo):
    Phylo.draw(drzewo)

def zapisz_drzewo_kradzione(drzewo, nazwa_pliku):
    """
    Zapisuje drzewo do pliku o podanej nazwie; 
    Jeśli nazwy nie podano - wypluwa drzewo na standardowe wyjście
    """
    Phylo.write(drzewo, nazwa_pliku, "phyloxml")


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--f", default=None, help="file to be read")
    #parser.add_argument("-output", "result_file", help="file to save result")

    args = parser.parse_args()

    print(wczytaj_drzewo(args.f))


if __name__ == "__main__":
    main()