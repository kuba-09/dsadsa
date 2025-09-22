# Piškvorky: hráč vs. počítač (bot)
import random

def vytvor_pole(velikost):
    return [[' ' for _ in range(velikost)] for _ in range(velikost)]

def vypis_pole(pole):
    velikost = len(pole)
    print('  ' + ' '.join(str(i) for i in range(velikost)))
    for idx, radek in enumerate(pole):
        print(str(idx) + ' ' + ' '.join(radek))

def je_vyhra(pole, hrac):
    velikost = len(pole)
    for radek in pole:
        if all(bunka == hrac for bunka in radek):
            return True
    for col in range(velikost):
        if all(pole[row][col] == hrac for row in range(velikost)):
            return True
    if all(pole[i][i] == hrac for i in range(velikost)):
        return True
    if all(pole[i][velikost - 1 - i] == hrac for i in range(velikost)):
        return True
    return False

def je_plne(pole):
    return all(bunka != ' ' for radek in pole for bunka in radek)

def tah_bota(pole):
    velikost = len(pole)
    volne = [(x, y) for x in range(velikost) for y in range(velikost) if pole[x][y] == ' ']
    return random.choice(volne) if volne else None

def main():
    velikost = 3
    pole = vytvor_pole(velikost)
    hraci = ['X', 'O']
    tah = 0
    while True:
        vypis_pole(pole)
        if tah % 2 == 0:
            hrac = 'X'
            print("Hráč X je na tahu.")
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
        else:
            import time, sys
            hrac = 'O'
            print("Bot je na tahu.", end='')
            for i in range(3):
                print('.', end='')
                sys.stdout.flush()
                time.sleep(0.5)
            print()
            tah_b = tah_bota(pole)
            if tah_b:
                x, y = tah_b
            else:
                print("Remíza!")
                break
        pole[x][y] = hrac
        if je_vyhra(pole, hrac):
            vypis_pole(pole)
            print(f"{('Hráč' if hrac == 'X' else 'Bot')} vyhrál!")
            break
        if je_plne(pole):
            vypis_pole(pole)
            print("Remíza!")
            break
        tah += 1

if __name__ == "__main__":
    main()
