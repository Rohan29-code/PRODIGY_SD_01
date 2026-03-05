

def celsius_to_fahrenheit(c):
    return (c * 9/5) + 32


def fahrenheit_to_celsius(f):
    return (f - 32) * 5/9


def main():
    print("🌡️ Temperature Conversion Program")
    print("-----------------------------------")

    try:
        temp = float(input("Enter the temperature value: "))
        choice = input("Convert to (C/F): ").strip().upper()

        if choice == "F":
            result = celsius_to_fahrenheit(temp)
            print(f"\nResult: {result:.2f}°F")

        elif choice == "C":
            result = fahrenheit_to_celsius(temp)
            print(f"\nResult: {result:.2f}°C")

        else:
            print("\nInvalid choice! Please enter C or F.")

    except ValueError:
        print("\nInvalid input! Please enter a numeric temperature.")


if __name__ == "__main__":
    main()