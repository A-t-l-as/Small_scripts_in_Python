import argparse
import csv
import sys

def main():
    parser = argparse.ArgumentParser(description='Export bytes from a binary file to CSV.')
    parser.add_argument('input', help='Input binary file path')
    parser.add_argument('-o', '--output', help='Output CSV file path (if not given, stdout)')
    parser.add_argument('--format', choices=['dec', 'hex', 'bin'], default='dec',
                        help='Format of byte values (default: dec)')
    parser.add_argument('--mode', choices=['single_row', 'rows', 'columns'], default='single_row',
                        help='Output mode: single_row (all bytes in one row), rows (each byte in separate row), columns (16 bytes per row)')
    parser.add_argument('--bytes_per_row', type=int, default=16,
                        help='Number of bytes per row for columns mode (default: 16)')

    # Jeśli nie podano żadnych argumentów, wyświetl pomoc i zakończ
    if len(sys.argv) == 1:
        parser.print_help()
        sys.exit(0)

    args = parser.parse_args()

    # Odczyt pliku binarnego
    try:
        with open(args.input, 'rb') as f:
            data = f.read()
    except FileNotFoundError:
        print(f"Error: File '{args.input}' not found.", file=sys.stderr)
        sys.exit(1)
    except Exception as e:
        print(f"Error reading file: {e}", file=sys.stderr)
        sys.exit(1)

    # Konwersja bajtów na tekst zgodnie z wybranym formatem
    if args.format == 'dec':
        values = [str(b) for b in data]
    elif args.format == 'hex':
        values = [f'0x{b:02x}' for b in data]
    elif args.format == 'bin':
        values = [f'{b:08b}' for b in data]

    # Przygotowanie wyjścia
    if args.output:
        out_f = open(args.output, 'w', newline='')
    else:
        out_f = sys.stdout

    writer = csv.writer(out_f)

    # Zapis w wybranym trybie
    if args.mode == 'single_row':
        writer.writerow(values)
    elif args.mode == 'rows':
        for val in values:
            writer.writerow([val])
    elif args.mode == 'columns':
        bpr = args.bytes_per_row
        for i in range(0, len(values), bpr):
            writer.writerow(values[i:i+bpr])

    if args.output:
        out_f.close()

if __name__ == '__main__':
    main()