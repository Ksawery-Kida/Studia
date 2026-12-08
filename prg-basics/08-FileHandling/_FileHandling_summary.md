# FILE HANDLING — najważniejsze rzeczy

## 1. Czytanie z pliku

Zawsze używaj `with`. Plik sam się zamknie po wyjściu z bloku.

```python
with open('example.txt', 'r') as file:   # 'r' = tylko odczyt (domyślne)
    content = file.read()                # cały plik jako jeden string
```

**Trzy sposoby czytania:**

```python
content = file.read()              # cały plik -> jeden string
lines = content.splitlines()       # string -> lista linii (bez \n)

for line in file:                  # linia po linii (z \n na końcu!)
    print(line, end="")            # end="" bo linia ma już swój \n
```

**Przydatne:**
- `sorted(lista)` – sortuje alfabetycznie
- `line.split()` – dzieli tekst na słowa, `len(...)` daje liczbę słów
- `"abc" in line` – sprawdza, czy tekst jest w linii
- `int(line)` – zamienia linię z liczbą na liczbę (np. suma samochodów)
- `open(name, 'r', encoding='utf-8')` – gdy w pliku są znaki specjalne (np. €)

**Najczęstszy błąd:** `FileNotFoundError`. Skrypt szuka pliku względem
folderu, z którego go odpalasz, a nie folderu, w którym leży skrypt.
Rozwiązanie: `cd` do folderu z plikiem, potem `python3 skrypt.py`.

## 2. Zapis do pliku

| Tryb | Co robi |
|------|---------|
| `'r'` | odczyt (domyślny) |
| `'w'` | zapis, **kasuje** starą zawartość albo tworzy plik |
| `'a'` | dopisuje na końcu, nic nie kasuje |

```python
with open('movie.txt', 'w') as file:
    file.write(f"Title: {title}\n")    # \n = nowa linia, sam się NIE dodaje
```

**Wzorce z zadań:**

```python
# kopiowanie pliku
with open(original, 'r') as f:
    content = f.read()
with open(target, 'w') as f:
    f.write(content)

# filtrowanie: czytaj jeden plik, zapisuj pasujące linie do drugiego
with open(src) as inp:
    with open(dst, 'w') as out:
        for line in inp:
            if job_title in line:
                out.write(line)

# dopisywanie (lista zakupów)
with open('shopping_list.txt', 'a') as f:
    f.write(product + "\n")
```

## 3. Wyrażenia regularne (regex)

Wzorzec opisujący, jakiego tekstu szukasz.

```python
import re
re.findall(pattern, text)   # lista WSZYSTKICH dopasowań
re.search(pattern, text)    # pierwsze dopasowanie gdziekolwiek w tekście
re.match(pattern, text)     # dopasowanie tylko od POCZĄTKU tekstu
```

**Ściąga ze składni:**

| Wzorzec | Znaczy |
|---------|--------|
| `\d` | cyfra |
| `\w` | litera, cyfra lub `_` |
| `[a-z]` | jedna mała litera |
| `[A-Za-z0-9_]` | litera, cyfra lub `_` |
| `+` | 1 lub więcej razy |
| `*` | 0 lub więcej razy |
| `{6,}` | co najmniej 6 razy |
| `{3}` | dokładnie 3 razy |
| `^` i `$` | początek i koniec tekstu |
| `\.` | kropka dosłownie (sama `.` to „dowolny znak") |

**Przykłady:**
- numer telefonu `555-123-4567` → `\d{3}-\d{3}-\d{4}`
- liczby z przecinkiem `1,234` → `\d{1,3}(,\d{3})+`
- login: min. 6 małych liter → `^[a-z]{6,}$`
- hasło: min. 8 znaków (litery, cyfry, `_`) → `^[A-Za-z0-9_]{8,}$`

Do walidacji całego tekstu dawaj `^` na początku i `$` na końcu. Inaczej
`re.match` zaakceptuje tekst, który tylko zaczyna się poprawnie.

Do ćwiczenia: regexone.com i regex101.com.

### Najważniejsze zadania z regexów (z rozwiązaniami)

**Zadanie A: suma wydatków z maila (`report.txt`).** Kwoty są zapisane jako
`€102`, `€30` itd. Plik ma znak €, więc trzeba `encoding='utf-8'`.

```python
import re

with open('report.txt', 'r', encoding='utf-8') as f:
    email = f.read()

amounts = re.findall(r'€(\d+)', email)   # ['102', '30', '15', '20']
total = 0
for amount in amounts:
    total += int(amount)                 # findall zwraca stringi!

print('Total spent:', total)              # 167
```

Nawias `(\d+)` w `findall` sprawia, że dostajesz tylko cyfry, bez znaku €.

**Zadanie B: login i hasło z klawiatury.**
- login: min. 6 znaków, tylko małe litery
- hasło: min. 8 znaków, tylko litery, cyfry i `_`

```python
import re

username = input("Username: ")
password = input("Password: ")

username_pattern = r'^[a-z]{6,}$'
password_pattern = r'^[A-Za-z0-9_]{8,}$'

username_match = re.match(username_pattern, username)
password_match = re.match(password_pattern, password)

if username_match and password_match:
    print("Username and password are correct")
else:
    print("Incorrect username or password")
```

`re.match` zwraca obiekt (czyli „prawda") albo `None` (czyli „fałsz"),
dlatego można go wstawić prosto do `if`.

**Zadanie C: wzorce na regex101.com** (tekst o Alice, John i Mike):

| Co znaleźć | Wzorzec | Wynik |
|------------|---------|-------|
| daty `March 12, 1992` | `[A-Z][a-z]+ \d{1,2}, \d{4}` | March 12, 1992; June 5, 1988 |
| telefony `555-123-4567` | `\d{3}-\d{3}-\d{4}` | oba numery |
| liczby z przecinkiem `1,234` | `\d{1,3}(?:,\d{3})+` | 1,234; 1,235 |
| imiona z wielkiej litery | `\b[A-Z][a-z]+\b` | patrz uwaga niżej |
| liczby całkowite | `(?<![\d,-])\d+(?![\d,-])` | 1992, 1988, 25, 30 |

Uwagi:
- Wzorzec na imiona złapie też słowa na początku zdania (`Her`, `They`,
  `In`) i nazwy miesięcy. Regex nie wie, co jest imieniem, tylko widzi
  wielką literę. W zadaniu wystarczy, że znajdzie `Alice`, `John`, `Mike`.
- Najprostsze `\b\d+\b` rozbiłoby daty i telefony na kawałki. Dlatego
  wzorzec na liczby całkowite wyklucza cyfry stojące obok `,` i `-`.

## 4. Obsługa błędów: try / except

Program się nie wysypie, gdy np. plik nie istnieje.

```python
try:
    with open(name) as file:
        print(file.read())
except FileNotFoundError:
    print("Nie ma takiego pliku")
```

Kod, który może wywołać błąd, daj do `try`. W `except` napisz, co zrobić
w razie błędu.

## 5. CSV

Plik CSV to tekst z wartościami rozdzielonymi przecinkami. Do wygodnej
obsługi jest moduł `csv`:

```python
import csv
with open('it_company.csv') as f:
    for row in csv.reader(f):
        # row to lista: row[0], row[1], ...
        ...
```

## Szybka pamięć

1. `with open(...)`, zawsze.
2. `'r'` czyta, `'w'` nadpisuje, `'a'` dopisuje.
3. `write()` nie dodaje `\n`, dodajesz go sam.
4. `read().splitlines()` albo `for line in file` do czytania linii.
5. `FileNotFoundError` to zwykle zły folder, nie zły kod.
6. Regex: `findall` do wyciągania, `^...$` do walidacji.
7. `try/except`, żeby program nie padał na błędach.

---

## Zadanie do samodzielnego napisania: Mini magazyn

Napisz program `warehouse.py`, który zarządza plikiem `products.txt`
(format każdej linii: `nazwa,cena`, tak jak w `test.py`).

**Część 1: dopisywanie (`'a'`)**
1. Napisz `add_product(file_name, name, price)`. Funkcja dopisuje produkt na końcu pliku.
2. Dopisz 5 produktów, przynajmniej jeden z ceną z przecinkiem dziesiętnym, np. `19.99`.

**Część 2: czytanie (`'r'`)**
3. Napisz `read_products(file_name)`. Funkcja zwraca listę krotek `(nazwa, cena)`, a cenę zamienia na `float`.
4. Wypisz produkty posortowane alfabetycznie.
5. Wypisz sumę wszystkich cen i najdroższy produkt.

**Część 3: filtrowanie (dwa pliki naraz)**
6. Zapisz do `cheap.txt` tylko produkty tańsze niż 100. Użyj `'w'`, czytaj z jednego pliku i zapisuj do drugiego, jak we wzorcu z sekcji 2.

**Część 4: błędy (`try/except`)**
7. Zapytaj użytkownika (`input`) o nazwę pliku do wczytania. Jeśli plik nie istnieje, wypisz komunikat i zapytaj ponownie, aż poda poprawną nazwę.
8. Obsłuż też linię z błędną ceną, np. `Mouse,abc`. Złap `ValueError`, pomiń taką linię i wypisz ostrzeżenie z numerem linii.

**Część 5: regex**
9. Dodawaj produkty tylko wtedy, gdy nazwa pasuje do `^[A-Z][a-z]+$` (jedno słowo z wielkiej litery), a cena do `^\d+(\.\d{1,2})?$`. Użyj `re.match`. Przy złym formacie wypisz błąd i nic nie zapisuj.

**Część 6: CSV**
10. Wczytaj `products.txt` przez `csv.reader` i zapisz wynik do `products.csv` przez `csv.writer`, z nagłówkiem `name,price` na początku.
11. Wczytaj `products.csv` przez `csv.DictReader` i wypisz produkty w formie `Laptop costs 1200`.

**Część 7: raport**
12. Zapisz do `report_warehouse.txt` raport: liczba produktów, suma, średnia cena i lista produktów od najdroższego do najtańszego. Pamiętaj o `\n`.

**Bonus:** menu w pętli (`1. Dodaj  2. Pokaż  3. Raport  4. Wyjdź`), żeby wszystko działało jako jeden program.

Wskazówki: użyj `with`, `if __name__ == "__main__":` i odpalaj skrypt z folderu `08-FileHandling`.
