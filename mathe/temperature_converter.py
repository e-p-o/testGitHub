"""Temperaturumwandlung: Celsius <-> Fahrenheit."""


def celsius_to_fahrenheit(c: float) -> float:
    return c * 9 / 5 + 32


def fahrenheit_to_celsius(f: float) -> float:
    return (f - 32) * 5 / 9


def main() -> None:
    print("Temperatur Umwandlung:")
    print("  1) Celsius -> Fahrenheit")
    print("  2) Fahrenheit -> Celsius")
    print("  q) Verlassen")

    while True:
        choice = input("\nWähle eine Option (1/2/q): ").strip().lower()

        if choice == "q":
            print("Ciao!")
            break

        if choice not in ("1", "2"):
            print("Ungültige Eingabe, bitte wähle 1, 2 oder q.")
            continue

        try:
            value = float(input("Temperatur: ").replace(",", "."))
        except ValueError:
            print("Eingabe ist keine gültige Zahl, bitte nochmal.")
            continue

        if choice == "1":
            print(f"{value:.2f} °C = {celsius_to_fahrenheit(value):.2f} °F")
        else:
            print(f"{value:.2f} °F = {fahrenheit_to_celsius(value):.2f} °C")


if __name__ == "__main__":
    main()
