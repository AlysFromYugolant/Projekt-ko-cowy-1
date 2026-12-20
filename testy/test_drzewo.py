import pytest
from drzewo import parsuj_drzewo_manualne, zmień_nazwę_liścia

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