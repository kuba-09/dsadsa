# Piškvorky pro dva hráče (konzole)

import sys

def vytvor_pole(velikost):
    return [[' ' for _ in range(velikost)] for _ in range(velikost)]

def vypis_pole(pole):
    velikost = len(pole)
    print('  ' + ' '.join(str(i) for i in range(velikost)))
    for idx, radek in enumerate(pole):
        print(str(idx) + ' ' + ' '.join(radek))

def je_vyhra(pole, hrac):
    velikost = len(pole)
    # řádky
    for radek in pole:
        if all(bunka == hrac for bunka in radek):
            return True
    # sloupce
    for col in range(velikost):
        if all(pole[row][col] == hrac for row in range(velikost)):
            return True
    # diagonály
    if all(pole[i][i] == hrac for i in range(velikost)):
        return True
    if all(pole[i][velikost - 1 - i] == hrac for i in range(velikost)):
        return True
    return False

def je_plne(pole):
    return all(bunka != ' ' for radek in pole for bunka in radek)

def main():
    velikost = 3
    pole = vytvor_pole(velikost)
    hraci = ['X', 'O']
    tah = 0
    while True:
        vypis_pole(pole)
        hrac = hraci[tah % 2]
        print(f"Hráč {hrac} je na tahu.")
        try:
            x = int(input("Zadej řádek: "))
            y = int(input("Zadej sloupec: "))
        except ValueError:
            print("Zadej čísla!")
            continue
        if x < 0 or x >= velikost or y < 0 or y >= velikost:
            print("Mimo pole!")
            continue
        if pole[x][y] != ' ':
            print("Toto pole je již obsazené!")
            continue
        pole[x][y] = hrac
        if je_vyhra(pole, hrac):
            vypis_pole(pole)
            print(f"Hráč {hrac} vyhrál!")
            break
        if je_plne(pole):
            vypis_pole(pole)
            print("Remíza!")
            break
        tah += 1

if __name__ == "__main__":
    main()
