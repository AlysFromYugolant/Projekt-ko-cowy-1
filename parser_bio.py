from io import StringIO   #StringIO - bufor tekstowy w pamięci, z którego można czytać i do którego można pisać jak do pliku
from Bio import Phylo

def parsuj_drzewo_biopython(tekst):     #zamienia napis Newick na drzewo z Biopythona
    return Phylo.read(StringIO(tekst), "newick")   #format wejścia newick, StringIO wkłada napis do bufora pamięci, Phylo.read() - czyta bufor i zwraca gotowe drzewo

def liście_biopython(drzewo):     #zwraca listę liści drzewa
    # get_terminals() zwraca węzły końcowe (terminals), czyli liście, od lewej do prawej
    return drzewo.get_terminals()

def zmień_nazwę_liścia_biopython(drzewo, stara, nowa):      #zmienia nazwę każdego liścia o nazwie stara na nowa
    for liść in drzewo.get_terminals():   #przechodzimy po wszystkich liściach
        if liść.name == stara:            #nazwa liścia leży w polu name
            liść.name = nowa


def drzewo_biopython_na_newick(drzewo):     #zamienia drzewo z Biopythona z powrotem na napis Newick."""
    bufor = StringIO()
    Phylo.write(drzewo, bufor, "newick", plain=True)     #plain=True - zapisuje samą strukturę i nazwy liści, bez długości krawędzi i bez etykiet węzłów wewnętrznych
    return bufor.getvalue().strip()       # getvalue() zwraca zapisany tekst
