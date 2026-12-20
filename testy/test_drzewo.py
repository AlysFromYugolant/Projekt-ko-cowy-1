import pytest
from drzewo import parsuj_drzewo_manualne, zmień_nazwę_liścia, drzewo_na_newick

def test_parser_czyta_liście():
    drzewo = parsuj_drzewo_manualne("((a,c),b);")        #drzewo z napisu
    nazwy = [liść.nazwa for liść in drzewo.liście()]    #lista nazw wszystkich liści
    assert nazwy == ["a", "c", "b"]                     #czy drzewo zostało poprawnie odczytane

def test_spacje():
    drzewo = parsuj_drzewo_manualne(" ( (a , c) , b ) ; ")
    nazwy = [liść.nazwa for liść in drzewo.liście()]
    assert nazwy == ["a", "c", "b"]

def test_parser_odrzuca_zly_napis():
    with pytest.raises(ValueError):
        parsuj_drzewo_manualne("((a,c),b;")              #brakuje nawiasu

def test_zmiana_nazwy_liścia():
    drzewo = parsuj_drzewo_manualne("((a,c),b);")        #budowanie drzewa
    zmień_nazwę_liścia(drzewo, "a", "z")                 #zamieniamy a na z
    nazwy = [liść.nazwa for liść in drzewo.liście()]
    assert nazwy == ["z", "c", "b"]

def test_drzewo_na_newick_odtwarza_napis():
    drzewo = parsuj_drzewo_manualne("((a,c),b);")
    assert drzewo_na_newick(drzewo) == "((a,c),b);"

def test_zmiana_etykiety_i_zapis():
    drzewo = parsuj_drzewo_manualne("((a,c),b);")
    zmień_nazwę_liścia(drzewo, "a", "z")
    assert drzewo_na_newick(drzewo) == "((z,c),b);"