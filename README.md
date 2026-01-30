# Passwort-Generator

```
╔════════════════════════════════════════════════════════════════════════════════════════╗
║                                                                                        ║
║   ██████╗  █████╗ ███████╗███████╗██╗    ██╗ ██████╗ ██████╗ ████████╗                 ║
║   ██╔══██╗██╔══██╗██╔════╝██╔════╝██║    ██║██╔═══██╗██╔══██╗╚══██╔══╝                 ║
║   ██████╔╝███████║███████╗███████╗██║ █╗ ██║██║   ██║██████╔╝   ██║                    ║
║   ██╔═══╝ ██╔══██║╚════██║╚════██║██║███╗██║██║   ██║██╔══██╗   ██║                    ║
║   ██║     ██║  ██║███████║███████║╚███╔███╔╝╚██████╔╝██║  ██║   ██║                    ║
║   ╚═╝     ╚═╝  ╚═╝╚══════╝╚══════╝ ╚══╝╚══╝  ╚═════╝ ╚═╝  ╚═╝   ╚═╝                    ║
║                                                                                        ║
║      ██████╗ ███████╗███╗   ██╗███████╗██████╗  █████╗ ████████╗ ██████╗ ██████╗       ║
║     ██╔════╝ ██╔════╝████╗  ██║██╔════╝██╔══██╗██╔══██╗╚══██╔══╝██╔═══██╗██╔══██╗      ║
║     ██║  ███╗█████╗  ██╔██╗ ██║█████╗  ██████╔╝███████║   ██║   ██║   ██║██████╔╝      ║
║     ██║   ██║██╔══╝  ██║╚██╗██║██╔══╝  ██╔══██╗██╔══██║   ██║   ██║   ██║██╔══██╗      ║
║     ╚██████╔╝███████╗██║ ╚████║███████╗██║  ██║██║  ██║   ██║   ╚██████╔╝██║  ██║      ║
║      ╚═════╝ ╚══════╝╚═╝  ╚═══╝╚══════╝╚═╝  ╚═╝╚═╝  ╚═╝   ╚═╝    ╚═════╝ ╚═╝  ╚═╝      ║
║                                                                                        ║
╚════════════════════════════════════════════════════════════════════════════════════════╝
```

Ein kryptographisch sicherer Passwort-Generator in Python mit flexiblen Konfigurationsoptionen.

## Features

- **Kryptographisch sicher**: Verwendet Python's `secrets`-Modul für maximale Sicherheit
- **Flexible Zeichenkategorien**: Wähle aus verschiedenen Zeichentypen:
  - Zahlen (0-9)
  - Großbuchstaben (A-Z)
  - Kleinbuchstaben (a-z)
  - Sonderzeichen (!@#$%^&*...)
- **Beliebige Kombinationen**: Jede Kombination der Zeichenkategorien ist möglich
- **Mehrere Passwörter**: Generiere mehrere Passwörter auf einmal
- **Variable Länge**: Frei wählbare Passwortlänge

## Voraussetzungen

- Python 3.6 oder höher
- Keine zusätzlichen Pakete erforderlich (verwendet nur Python-Standardbibliothek)

## Installation

1. Repository klonen:
```bash
git clone https://github.com/hawimmer/password-generator.git
cd password-generator
```

2. Skript ausführen:
```bash
python password-generator.py
```

## Verwendung

### Interaktiver Modus

Starte das Programm einfach mit:
```bash
python password-generator.py
```

Das Programm führt dich durch folgende Schritte:

1. **Anzahl der Passwörter**: Wie viele Passwörter sollen generiert werden?
2. **Passwortlänge**: Wie viele Zeichen soll jedes Passwort haben?
3. **Zeichenkategorien**: Welche Zeichen sollen verwendet werden?
   - Zahlen (j/n)
   - Großbuchstaben (j/n)
   - Kleinbuchstaben (j/n)
   - Sonderzeichen (j/n)

### Beispiel

```
╔════════════════════════════════════════════════════════════════╗
║                    PASSWORT GENERATOR                          ║
╚════════════════════════════════════════════════════════════════╝

Anzahl der zu generierenden Passwörter: 5
Eingabe der Zeichenanzahl pro Passwort: 16

Welche Zeichen sollen verwendet werden?
Zahlen (0-9) (j/n): j
Großbuchstaben (A-Z) (j/n): j
Kleinbuchstaben (a-z) (j/n): j
Sonderzeichen (!@#$...) (j/n): n

======================================================================
Generierte Passwörter (5 Stück, je 16 Zeichen):
======================================================================
 1. aB3xK9mN2pQ7rS5t
 2. dE6fG9hJ2kL5nM8q
 3. uV1wX4yZ7bC0eF3h
 4. iJ6kL9mN2pQ5rS8t
 5. vW1xY4zA7bC0dE3f
======================================================================
```

## Funktionsweise als Python-Modul

Das Skript kann auch als Modul importiert werden:

```python
from password_generator import generate_password

# Generiere ein einzelnes Passwort
password = generate_password(
    length=16,
    use_digits=True,
    use_uppercase=True,
    use_lowercase=True,
    use_special=True
)

print(password)
```

## Sicherheitshinweise

- Dieses Tool verwendet `secrets.choice()` aus der Python-Standardbibliothek, das kryptographisch sichere Zufallszahlen generiert
- Passwörter werden nur im Terminal angezeigt und nicht gespeichert
- Für maximale Sicherheit wird empfohlen:
  - Alle Zeichenkategorien zu verwenden
  - Mindestens 12-16 Zeichen zu wählen
  - Für jeden Dienst ein eigenes, einzigartiges Passwort zu verwenden

## Zeichenkategorien im Detail

| Kategorie        | Zeichen                                          | Anzahl |
|------------------|--------------------------------------------------|--------|
| Zahlen           | 0-9                                              | 10     |
| Großbuchstaben   | A-Z                                              | 26     |
| Kleinbuchstaben  | a-z                                              | 26     |
| Sonderzeichen    | !"#$%&'()*+,-./:;<=>?@[\]^_`{\|}~              | 32     |

## Projektstruktur

```
password-generator/
├── password-generator.py    # Hauptprogramm
├── README.md               # Diese Datei
└── .gitignore             # Git-Konfiguration
```