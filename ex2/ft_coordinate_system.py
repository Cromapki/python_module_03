import math

def get_player_pos() -> tuple[float, float, float]:
    while True:
        raw = input("Enter new coordinates as floats in format 'x,y,z': ")
        try:
            x_str, y_str, z_str = [p.strip() for p in raw.split(",")]
        except ValueError:
            print("Invalid syntax")
            continue
        values: list[float] = []
        is_valid = True
        for item in (x_str, y_str, z_str):
            try:
                values.append(float(item))
            except ValueError as e:
                print(f"Error on parameter '{item}': {e}")
                is_valid = False
                break
        if is_valid:
            return (values[0], values[1], values[2])


def calculate_distance(
        coords1: tuple[float, float, float],
        coords2: tuple[float, float, float],
) -> float:
    x1, y1, z1 = coords1
    x2, y2, z2 = coords2
    result = math.sqrt((x2 - x1) ** 2 + (y2 - y1) ** 2 + (z2 - z1) ** 2)
    return result


def ft_coordinate_system() -> None:
    print("=== Game Coordinate System ===")
    center: tuple[float, float, float] = (0.0, 0.0, 0.0)
    print("Get a first set of coordinates")
    coords_01 = get_player_pos()
    x1, y1, z1 = coords_01
    print(f"Got a first tuple: {coords_01}")
    print(f"It includes: X={x1}, Y={y1}, Z={z1}")
    center_distance = round(calculate_distance(coords_01, center), 4)
    print(f"Distance to center: {center_distance}")
    print("Get a second set of coordinates")
    coords_02 = get_player_pos()
    coords_distance = round(calculate_distance(coords_01, coords_02), 4)
    print(f"Distance between the 2 sets of coordinates: {coords_distance}")


if __name__ == "__main__":
    ft_coordinate_system()
