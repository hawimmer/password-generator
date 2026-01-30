import secrets
import string

# Zeichenkategorien definieren
DIGITS = string.digits  # 0-9
UPPERCASE = string.ascii_uppercase  # A-Z
LOWERCASE = string.ascii_lowercase  # a-z
SPECIAL = "!\"#$%&'()*+,-./:;<=>?@[\\]^_`{|}~"  # Sonderzeichen


def generate_password(length, use_digits=True, use_uppercase=True,
                      use_lowercase=True, use_special=True):
    """
    Generiert ein kryptographisch sicheres Passwort.

    Args:
        length: Anzahl der Zeichen im Passwort
        use_digits: Zahlen verwenden (0-9)
        use_uppercase: Großbuchstaben verwenden (A-Z)
        use_lowercase: Kleinbuchstaben verwenden (a-z)
        use_special: Sonderzeichen verwenden

    Returns:
        Zufälliges Passwort als String
    """
    # Verfügbare Zeichen basierend auf Auswahl zusammenstellen
    available_chars = ""

    if use_digits:
        available_chars += DIGITS
    if use_uppercase:
        available_chars += UPPERCASE
    if use_lowercase:
        available_chars += LOWERCASE
    if use_special:
        available_chars += SPECIAL

    # Mindestens eine Kategorie muss gewählt sein
    if not available_chars:
        raise ValueError("Mindestens eine Zeichenkategorie muss ausgewählt sein.")

    # Passwort generieren
    return ''.join(
        secrets.choice(available_chars)
        for _ in range(length)
    )


def get_yes_no_input(prompt):
    """
    Hilfsfunktion für Ja/Nein-Eingaben.

    Args:
        prompt: Frage an den Benutzer

    Returns:
        True für Ja, False für Nein
    """
    while True:
        answer = input(f"{prompt} (j/n): ").strip().lower()
        if answer in ['j', 'ja']:
            return True
        elif answer in ['n', 'nein']:
            return False
        else:
            print("Bitte 'j' für Ja oder 'n' für Nein eingeben.")


# Hauptprogramm
def main():
    print("""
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
    """)

    # Anzahl der Passwörter abfragen
    while True:
        try:
            user_input = input("\nAnzahl der zu generierenden Passwörter: ")

            if not user_input.strip():
                print("Fehler: Eingabe darf nicht leer sein.")
                continue

            count = int(user_input)

            if count <= 0:
                print("Fehler: Anzahl muss positiv sein.")
                continue

            break

        except ValueError:
            print("Fehler: Bitte eine gültige Zahl eingeben.")

    # Länge des Passworts abfragen
    while True:
        try:
            user_input = input("Eingabe der Zeichenanzahl pro Passwort: ")

            if not user_input.strip():
                print("Fehler: Eingabe darf nicht leer sein.")
                continue

            length = int(user_input)

            if length <= 0:
                print("Fehler: Zeichenanzahl muss positiv sein.")
                continue

            break

        except ValueError:
            print("Fehler: Bitte eine gültige Zahl eingeben.")

    # Zeichenkategorien abfragen
    print("\nWelche Zeichen sollen verwendet werden?")
    use_digits = get_yes_no_input("Zahlen (0-9)")
    use_uppercase = get_yes_no_input("Großbuchstaben (A-Z)")
    use_lowercase = get_yes_no_input("Kleinbuchstaben (a-z)")
    use_special = get_yes_no_input("Sonderzeichen (!@#$...)")

    # Passwörter generieren
    try:
        print("\n" + "=" * 70)
        print(f"Generierte Passwörter ({count} Stück, je {length} Zeichen):")
        print("=" * 70)

        for i in range(count):
            password = generate_password(
                length,
                use_digits=use_digits,
                use_uppercase=use_uppercase,
                use_lowercase=use_lowercase,
                use_special=use_special
            )
            print(f"{i+1:2d}. {password}")

        print("=" * 70)
        input("\nDrücke Enter zum Beenden...")

    except ValueError as e:
        print(f"\nFehler: {e}")


if __name__ == "__main__":
    main()