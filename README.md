# Część I — praca z drzewami filogenetycznymi (Newick)

Program w Pythonie do wczytywania drzew filogenetycznych w formacie Newick, opcjonalnej zmiany etykiety liścia oraz wypisywania lub zapisywania wizualizacji.

## Struktura projektu

- `drzewo.py` — własna implementacja struktury drzewa (`Węzeł`), ręczny parser Newick (`parsuj_drzewo_manualne`), zmiana etykiety liścia (`zmień_nazwę_liścia`) oraz serializacja z powrotem do Newick (`drzewo_na_newick`).
- `moj_skrypt.py` — interfejs wiersza poleceń (`argparse`), obsługa wejścia `-t` / `-f`, integracja z `Bio.Phylo` oraz wypisywanie/zapisywanie wyniku.
- `Readme.md` — ten plik.

## Wymagania

- Python 3.10+
- `biopython` (`Bio.Phylo`)

Instalacja zależności:

```bash
pip install biopython
