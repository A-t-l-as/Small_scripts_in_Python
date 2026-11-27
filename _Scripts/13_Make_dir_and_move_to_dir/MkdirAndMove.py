import os
import shutil

# Ścieżka do katalogu z plikami
katalog_zrodlowy = '.'  # bieżący katalog

# Przetwarzanie wszystkich plików w katalogu
for nazwa_pliku in os.listdir(katalog_zrodlowy):
    sciezka_pliku = os.path.join(katalog_zrodlowy, nazwa_pliku)

    if os.path.isfile(sciezka_pliku):
        # Nazwa folderu = nazwa pliku bez rozszerzenia
        nazwa_folderu = os.path.splitext(nazwa_pliku)[0]
        sciezka_folderu = os.path.join(katalog_zrodlowy, nazwa_folderu)

        # Tworzenie folderu, jeśli nie istnieje
        os.makedirs(sciezka_folderu, exist_ok=True)

        # Nowa ścieżka do pliku
        nowa_sciezka_pliku = os.path.join(sciezka_folderu, nazwa_pliku)

        # Przenoszenie pliku
        shutil.move(sciezka_pliku, nowa_sciezka_pliku)
        print(f"Przeniesiono: {nazwa_pliku} → {sciezka_folderu}/")