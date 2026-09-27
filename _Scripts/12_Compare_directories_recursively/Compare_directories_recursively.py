import os
import hashlib

def oblicz_hash(plik):
    """Zwraca hash SHA256 dla danego pliku."""
    hasher = hashlib.sha256()
    with open(plik, 'rb') as f:
        for blok in iter(lambda: f.read(4096), b''):
            hasher.update(blok)
    return hasher.hexdigest()

def pobierz_plikilistę(katalog):
    """Zwraca słownik {ścieżka_wzgledna: ścieżka_bezwzględna} dla wszystkich plików."""
    pliki = {}
    for root, _, files in os.walk(katalog):
        for nazwa in files:
            sciezka_abs = os.path.join(root, nazwa)
            sciezka_rel = os.path.relpath(sciezka_abs, katalog)
            pliki[sciezka_rel] = sciezka_abs
    return pliki

def porownaj_katalogi(dir1, dir2):
    pliki1 = pobierz_plikilistę(dir1)
    pliki2 = pobierz_plikilistę(dir2)

    tylko_w_1 = sorted(set(pliki1.keys()) - set(pliki2.keys()))
    tylko_w_2 = sorted(set(pliki2.keys()) - set(pliki1.keys()))
    wspolne = sorted(set(pliki1.keys()) & set(pliki2.keys()))

    takie_same = []
    rozne = []

    for plik in wspolne:
        if oblicz_hash(pliki1[plik]) == oblicz_hash(pliki2[plik]):
            takie_same.append(plik)
        else:
            rozne.append(plik)

    print("Tylko w pierwszym katalogu:")
    for p in tylko_w_1:
        print("  ", p)

    print("\nTylko w drugim katalogu:")
    for p in tylko_w_2:
        print("  ", p)

    print("\nRozne pliki (inna zawartosc):")
    for p in rozne:
        print("  ", p)

    print("\nIdentyczne pliki:")
    for p in takie_same:
        print("  ", p)

# Przykład użycia:
porownaj_katalogi("E:/scripts-tools/Scripts_1_0", "E:/scripts-tools/Scripts_2_0")
