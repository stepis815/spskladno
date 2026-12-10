




for cislo in range(1, 50):
    if cislo%3 == 0:
        print("Fizz")
        continue
    elif cislo%7 == 0:
        print(f"STOP na čísle {cislo}")
        break
    else:
        print(cislo)


