class Węzeł:                        #jeden węzeł drzewa

    def __init__(self, nazwa=None, dzieci=None):
        self.nazwa = nazwa          #nazwę mają tylko liście (węzły bez dzieci)
        self.dzieci = dzieci or []  #lista dzieci (liść ma pustą)

    def czy_liść(self):
        return not self.dzieci      #liść => brak dzieci

    def liście(self):               #zwraca listę wszystkich liści pod tym węzłem
        if self.czy_liść():
            return [self]           #liść zwraca listę z samym sobą
        wynik = []
        for dziecko in self.dzieci:
            wynik = wynik + dziecko.liście()  #sklejenie list liści dzieci
        return wynik


def parsuj_drzewo_manualne(tekst):   #zamienia napis Newick na drzewo zbudowane z obiektów Węzeł
    tekst = "".join(tekst.split())  #usuwa wszytskie białe znaki z tekstu
    if not tekst.endswith(";"):
        raise ValueError("Brakuje średnika na końcu")
    tekst = tekst[:-1]              #odcięcie średnika

    korzen, pozycja = wczytaj_wezel(tekst, 0)   #zacznij od pierwszego znaku
    if pozycja != len(tekst):         #coś zostało, czyli błąd
        raise ValueError("Niepoprawny zapis drzewa")
    return korzen


def wczytaj_wezel(tekst, pozycja):      #czyta jeden węzeł, zwraca węzeł i miejsce w którym skończył
    #przypadek 1: węzeł z dziećmi "(...)"
    if pozycja < len(tekst) and tekst[pozycja] == "(":
        pozycja += 1                    #przejdź za "("
        dzieci = []
        while True:
            dziecko, pozycja = wczytaj_wezel(tekst, pozycja)    #wczytaj jedno dziecko tego węzła i dopisz je do jego listy dzieci
            dzieci.append(dziecko)

            if pozycja >= len(tekst):
                raise ValueError("Brakuje nawiasu )")
            if tekst[pozycja] == ",":     #kolejne dziecko
                pozycja += 1
            elif tekst[pozycja] == ")":   #koniec dzieci
                return Węzeł(dzieci=dzieci), pozycja + 1    #pozycja + 1 - przejscie na kolejny znak
            else:
                raise ValueError("Nieoczekiwany znak")

    #przypadek 2: liść, brak nawiasu
    start = pozycja     #początek nazwy liścia
    while pozycja < len(tekst) and tekst[pozycja] not in "(),;":    #dopóki nie skończy się nazwa liścia, zliczamy ilość znaków w nazwie liścia
        pozycja += 1
    nazwa = tekst[start:pozycja]            #nazwa zaczyna się w punkcie start i kończy w punkcie pozycja
    if not nazwa:
        raise ValueError("Liść bez nazwy")
    return Węzeł(nazwa), pozycja


def zmień_nazwę_liścia(drzewo, stara, nowa):
    for liść in drzewo.liście():     #przejdź po każdym liściu z listy
        if liść.nazwa == stara:      #czy liść ma starą nazwę
            liść.nazwa = nowa

def drzewo_na_napis(węzeł):         #zamienia drzewo (obiekty Węzeł) z powrotem na napis Newick, bez średnika
    if węzeł.czy_liść():
        return węzeł.nazwa                           #liść - sama nazwa
    napisy_dzieci = []                               #zbieranie napisów dzieci
    for dziecko in węzeł.dzieci:
        napisy_dzieci.append(drzewo_na_napis(dziecko))   #rekurencja - napis każdego dziecka
    return "(" + ",".join(napisy_dzieci) + ")"       #sklejenie dzieci przecinkami w nawiasach


def drzewo_na_newick(drzewo):       #zamienia drzewo na newick (ze średnikiem na końcu)
    return drzewo_na_napis(drzewo) + ";"