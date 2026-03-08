# Generator haseł (Python + ttkbootstrap)

Aplikacja desktopowa napisana w Pythonie, służąca do generowania losowych, bezpiecznych haseł. Program posiada graficzny interfejs użytkownika oparty na **ttkbootstrap**, umożliwia szybkie tworzenie haseł o dowolnej długości oraz kopiowanie ich do schowka jednym kliknięciem.

Projekt został zorganizowany w sposób modułowy (OOP), co ułatwia rozwój, testowanie i dalszą rozbudowę aplikacji.

---

## Cel projektu

Celem projektu jest stworzenie prostego, ale estetycznego i funkcjonalnego narzędzia, które:

- generuje losowe hasła o zadanej długości,
- korzysta z pełnego zestawu znaków ASCII (litery, cyfry, symbole),
- pozwala użytkownikowi szybko skopiować hasło do schowka,
- posiada przejrzysty interfejs graficzny,
- jest napisane w architekturze obiektowej i podzielone na moduły.

Projekt prezentuje umiejętność pracy z GUI, organizacji kodu w OOP, modularności oraz stosowania dobrych praktyk programistycznych.

---

## Technologie

- **Python 3**
- **ttkbootstrap** – nowoczesny interfejs graficzny
- **tkinter** – podstawowy framework GUI
- **pyperclip** – kopiowanie danych do schowka
- **string** – generowanie zestawu znaków
- **OOP + moduły** – architektura projektu

---

## Zrzuty ekranu

### Główne okno aplikacji

![Głowne menu](images/Ekran_glowny.PNG)
*Głowne menu - ekran widoczny po włączeniu aplikacji*





### Kopiowanie hasła

![Po wygenorowaniu hasła](images/Ekran_koncowy.PNG)
*Ekran widoczny po wygenerowaniu i skopiowaniu hasła*



---

## Funkcjonalności aplikacji

- Wprowadzanie długości hasła.
- Generowanie losowego hasła z:
  - małych i dużych liter,
  - cyfr,
  - znaków specjalnych.
- Kopiowanie hasła do schowka.
- Walidacja danych wejściowych.
- Interfejs w stylu *darkly* (ttkbootstrap).
- Architektura obiektowa (klasa `PasswordGen`).
- Podział na moduły:
  - logika generowania,
  - GUI,
  - konfiguracja,
  - punkt startowy.

---

## Struktura projektu

```
password_generator/
│── main.py          # punkt startowy aplikacji
│── gui.py           # klasa odpowiedzialna za GUI
│── generator.py     # logika generowania haseł
│── config.py        # ustawienia aplikacji (tytuł, rozmiar, motyw)
│── README.md        # dokumentacja projektu
│── .gitignore       # ignorowane pliki i foldery
│── images/          # zrzuty ekranu i grafiki używane w dokumentacji
```

---

## Uruchomienie

Instalacja zależności:

```bash
pip install ttkbootstrap pyperclip
```

Uruchomienie aplikacji:

```bash
python main.py
```

---

## Możliwe ulepszenia

- dodanie opcji wyboru zestawu znaków (np. bez symboli),
- zapis wygenerowanych haseł do pliku CSV,
- szyfrowanie zapisanych haseł (np. AES),
- generator klucza szyfrującego,
- historia wygenerowanych haseł,
- tryb jasny/ciemny przełączany w GUI,
- testy jednostkowe dla modułu `generator.py`.

