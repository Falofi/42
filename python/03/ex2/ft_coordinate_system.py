import math


def get_player_pos() -> tuple[float, float, float]:
    while True:
        coords = input("Enter new coordinates as floats in format 'x,y,z': ")
        try:
            x, y, z = coords.split(',')
        except ValueError:
            print("Invalid syntax")
            continue
        values: list[float] = []
        for piece in (x, y, z):
            try:
                values.append(float(piece))
            except ValueError as e:
                print(f"Error on parameter '{piece}': {e}")
                break
        else:
            return (values[0], values[1], values[2])


def main() -> None:
    print("=== Game Coordinate System ===\n")
    print("Get a first set of coordinates")
    first_coords = get_player_pos()
    print(f"Got a first tuple: {first_coords}")
    print(f"It includes: X={first_coords[0]}, Y={first_coords[1]}, "
          f"Z={first_coords[2]}")
    dist_center = math.sqrt(first_coords[0]**2 + first_coords[1]**2
                            + first_coords[2]**2)
    print(f"Distance to center: {round(dist_center, 4)}\n")
    print("Get a second set of coordinates")
    second_coords = get_player_pos()
    dist = math.sqrt((second_coords[0] - first_coords[0])**2
                     + (second_coords[1] - first_coords[1])**2
                     + (second_coords[2] - first_coords[2])**2)
    print(f"Distance between the 2 sets of coordinates: {round(dist, 4)}")


if __name__ == "__main__":
    main()
