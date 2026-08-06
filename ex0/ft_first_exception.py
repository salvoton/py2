#!/usr/bin/env python3

def input_temperature(temp_str: str) -> int:
    temp_int: int = int(temp_str)
    return temp_int


def test_temperature() -> None:
    print("=== Garden Temperature ===")
    print()

    for temp_str in ("25", "abc"):
        print(f"Input data is '{temp_str}'")
        try:
            temperature: int = input_temperature(temp_str)
            print(f"Temperature is now {temperature}°C")
        except Exception as error:
            print("Caught input_temperature error:", error)
        print()

    print("All tests completed - program didn't crash!")


if __name__ == "__main__":
    test_temperature()
