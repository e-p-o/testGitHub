"""Simple temperature converter: Celsius <-> Fahrenheit."""


def celsius_to_fahrenheit(c: float) -> float:
    return c * 9 / 5 + 32


def fahrenheit_to_celsius(f: float) -> float:
    return (f - 32) * 5 / 9


def main() -> None:
    print("Temperature Converter")
    print("  1) Celsius -> Fahrenheit")
    print("  2) Fahrenheit -> Celsius")
    print("  q) Quit")

    while True:
        choice = input("\nChoose an option (1/2/q): ").strip().lower()

        if choice == "q":
            print("Goodbye!")
            break

        if choice not in ("1", "2"):
            print("Invalid choice, please enter 1, 2 or q.")
            continue

        try:
            value = float(input("Enter the temperature: ").replace(",", "."))
        except ValueError:
            print("That's not a valid number, try again.")
            continue

        if choice == "1":
            print(f"{value:.2f} °C = {celsius_to_fahrenheit(value):.2f} °F")
        else:
            print(f"{value:.2f} °F = {fahrenheit_to_celsius(value):.2f} °C")


if __name__ == "__main__":
    main()
