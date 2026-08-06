#!/usr/bin/env python3

class PlantError(Exception):
    pass


def water_plant(plant_name: str) -> None:
    capitalized_name = plant_name.capitalize()

    if plant_name != capitalized_name:
        raise PlantError(f"Invalid plant name to water: '{plant_name}'")

    print(f"Watering {capitalized_name}: [OK]")


def test_watering_system() -> None:
    print("=== Garden Watering System ===")
    print()

    print("Testing valid plants...")
    print("Opening watering system")
    try:
        water_plant("Tomato")
        water_plant("Lettuce")
        water_plant("Carrots")
    finally:
        print("Closing watering system")

    print()
    print("Testing invalid plants...")
    print("Opening watering system")
    try:
        water_plant("Tomato")
        water_plant("lettuce")
        water_plant("Carrots")
    except PlantError as error:
        print("Caught PlantError:", error)
        print(".. ending tests and returning to main")
    finally:
        print("Closing watering system")


if __name__ == "__main__":
    test_watering_system()
    print()
    print("Cleanup always happens, even with errors!")
