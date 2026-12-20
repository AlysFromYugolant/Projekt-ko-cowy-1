import pytest
from parser_bio import parsuj_drzewo_biopython, liście_biopython, zmień_nazwę_liścia_biopython, drzewo_biopython_na_newick


def test_biopython_czyta_liście():
    drzewo = parsuj_drzewo_biopython("((a,c),b);")            #budowanie drzewo z napisu
    nazwy = [liść.name for liść in liście_biopython(drzewo)]
    assert nazwy == ["a", "c", "b"]                           #kolejność od lewej do prawej


def test_biopython_zmiana_nazwy():
    drzewo = parsuj_drzewo_biopython("((a,c),b);")
    zmień_nazwę_liścia_biopython(drzewo, "a", "z")
    nazwy = [liść.name for liść in liście_biopython(drzewo)]
    assert nazwy == ["z", "c", "b"]


def test_biopython_zapis_newick():
    drzewo = parsuj_drzewo_biopython("((a,c),b);")
    zmień_nazwę_liścia_biopython(drzewo, "a", "z")
    assert drzewo_biopython_na_newick(drzewo) == "((z,c),b);"