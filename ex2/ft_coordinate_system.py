import math


def calculate_dis(point1: tuple, point2: tuple) -> float:
    x1, y1, z1 = point1
    x2, y2, z2 = point2
    return math.sqrt((x2-x1)**2 + (y2-y1)**2 + (z2-z1)**2)


def ft_len(count_this: str) -> int:
    i = 0
    for _ in count_this:
        i += 1
    return i


def parse_tuple_here(coordinates: tuple, base_position: tuple) -> None:
    try:
        x, y, z = coordinates
        position_created = (int(x), int(y), int(z))
        print("Position created:", position_created)
        distance = calculate_dis(position_created, base_position)
        print(f"Distance between {base_position} and {position_created}: "
              f"{distance:.2f}\n")
    except ValueError as e:
        (message, ) = e.args
        print(f"Error parsing coordinates: {e}")
        print(f"Error details - Type: {e.__class__.__name__}, Args: "
              f"({message})\n")
    except Exception as e:
        (message, ) = e.args
        print(f"An error occured: {e}")
        print(f"Error details - Type: {e.__class__.__name__}, Args: "
              f"({message}) \n")


def parse_str_here(coordinates: str, base_position: tuple) -> None:
    try:
        print(f'Parsing coordinates: "{coordinates}"')
        coordinates = coordinates.split(',')
        if ft_len(coordinates) != 3:
            raise ValueError("3 required values to unpack")
        position_created = (int(coordinates[0]),
                            int(coordinates[1]), int(coordinates[2]))
        print("Position created:", position_created)
        distance = calculate_dis(position_created, base_position)
        print(f"Distance between {base_position} and {position_created}: "
              f"{distance:.2f}\n")
    except ValueError as e:
        (message, ) = e.args
        print(f"Error parsing coordinates: {e}")
        print(f"Error details - Type: {e.__class__.__name__}, Args: "
              f"({message})\n")
    except Exception as e:
        print(f"An error occured: {e}")
        print(f"Error details - Type: {e.__class__.__name__}, Args: "
              f"({e.args})\n")


def main() -> None:
    print("=== Game Coordinate System ===\n")
    base_position = (0, 0, 0)
    parse_tuple_here((10, 20, 5), base_position)
    parse_str_here("3,4,0", base_position)
    parse_str_here("abc,def,ghi", base_position)
    print("Unpacking demonstration:")
    x, y, z = (3, 4, 0)
    print(f"Player at x={x}, y={y}, z={z}")
    print(f"Coordinates: X={y}, Y={y}, Z={z}")


if __name__ == "__main__":
    try:
        main()
    except Exception as e:
        print(f"An error occured: {e}")
        print(f"Error details - Type: {e.__class__.__name__}, Args: "
              f"({e.args}) \n")
