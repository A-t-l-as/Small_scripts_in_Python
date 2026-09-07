#!/usr/bin/env python3
"""
Skrypt przeszukuje katalog "Sounds" (i wszystkie podkatalogi) w poszukiwaniu
plików JSON i wypisuje:

1. Plik o najdłuższej nazwie (spośród wszystkich znalezionych plików JSON)
   oraz długość tej nazwy.
2. Najdłuższy string znaleziony w polu "wavepack" (we wszystkich plikach JSON)
   oraz jego długość.
3. Najdłuższy string znaleziony w polu "wavePath" (we wszystkich plikach JSON)
   oraz jego długość.

Pola "wavepack" i "wavePath" są szukane rekurencyjnie w całej strukturze
JSON (również wewnątrz zagnieżdżonych obiektów/list), więc nie ma
znaczenia jak głęboko dane pole się znajduje.

Użycie:
    python3 analiza_sounds.py [ścieżka_do_katalogu_Sounds]

Jeśli ścieżka nie zostanie podana, skrypt szuka katalogu "Sounds"
w bieżącym katalogu roboczym.
"""

import json
import os
import sys


def find_json_files(root_dir):
    """Zwraca listę pełnych ścieżek do wszystkich plików .json
    znalezionych rekurencyjnie w podkatalogach root_dir."""
    json_files = []
    for dirpath, _dirnames, filenames in os.walk(root_dir):
        for fname in filenames:
            if fname.lower().endswith(".json"):
                json_files.append(os.path.join(dirpath, fname))
    return json_files


def collect_field_values(data, field_name, results):
    """Rekurencyjnie przeszukuje strukturę JSON (dict/list) w poszukiwaniu
    klucza field_name. Jeśli wartość jest stringiem - dodaje do results.
    Jeśli wartość jest listą stringów - dodaje każdy string osobno."""
    if isinstance(data, dict):
        for key, value in data.items():
            if key == field_name:
                if isinstance(value, str):
                    results.append(value)
                elif isinstance(value, list):
                    for item in value:
                        if isinstance(item, str):
                            results.append(item)
            # niezależnie od tego czy klucz pasował, szukamy dalej w głąb
            collect_field_values(value, field_name, results)
    elif isinstance(data, list):
        for item in data:
            collect_field_values(item, field_name, results)


def main():
    if len(sys.argv) > 1:
        sounds_dir = sys.argv[1]
    else:
        sounds_dir = "Sounds"

    if not os.path.isdir(sounds_dir):
        print(f"Błąd: katalog '{sounds_dir}' nie istnieje.")
        sys.exit(1)

    json_files = find_json_files(sounds_dir)

    if not json_files:
        print(f"Nie znaleziono żadnych plików .json w '{sounds_dir}'.")
        sys.exit(0)

    print(f"Znaleziono {len(json_files)} plik(ów) JSON w '{sounds_dir}'.\n")

    # 1. Najdłuższa nazwa pliku
    longest_name_path = max(json_files, key=lambda p: len(os.path.basename(p)))
    longest_name = os.path.basename(longest_name_path)

    print("=== Najdłuższa nazwa pliku ===")
    print(f"Plik:     {longest_name}")
    print(f"Ścieżka:  {longest_name_path}")
    print(f"Długość:  {len(longest_name)} znaków\n")

    # 2. i 3. Przeszukiwanie pól wavepack i wavePath
    wavepack_values = []  # lista (wartość, ścieżka_pliku)
    wavepath_values = []

    for path in json_files:
        try:
            with open(path, "r", encoding="utf-8") as f:
                data = json.load(f)
        except (json.JSONDecodeError, UnicodeDecodeError, OSError) as e:
            print(f"[OSTRZEŻENIE] Nie udało się wczytać '{path}': {e}")
            continue

        local_wavepack = []
        local_wavepath = []
        collect_field_values(data, "wavepack", local_wavepack)
        collect_field_values(data, "wavePath", local_wavepath)

        for v in local_wavepack:
            wavepack_values.append((v, path))
        for v in local_wavepath:
            wavepath_values.append((v, path))

    print("=== Pole \"wavepack\" ===")
    if wavepack_values:
        best_value, best_path = max(wavepack_values, key=lambda x: len(x[0]))
        print(f"Najdłuższy wpis: {best_value}")
        print(f"Długość:         {len(best_value)} znaków")
        print(f"Znaleziono w:    {best_path}\n")
    else:
        print("Nie znaleziono żadnego pola 'wavepack' w plikach JSON.\n")

    print("=== Pole \"wavePath\" ===")
    if wavepath_values:
        best_value, best_path = max(wavepath_values, key=lambda x: len(x[0]))
        print(f"Najdłuższy wpis: {best_value}")
        print(f"Długość:         {len(best_value)} znaków")
        print(f"Znaleziono w:    {best_path}\n")
    else:
        print("Nie znaleziono żadnego pola 'wavePath' w plikach JSON.\n")


if __name__ == "__main__":
    main()
