import sys


def set_categories(args: dict) -> None:
    categories: dict = {
        "Abundant": {},
        "Scarce": {},
        "Moderate": {}
    }
    for key, value in args.items():
        if value > 5:
            categories["Abundant"].update({key: value})
        elif value > 3:
            categories["Moderate"].update({key: value})
        else:
            categories["Scarce"].update({key: value})
    if categories["Abundant"] != {}:
        print("Abundant:", categories["Abundant"])
    if categories["Moderate"] != {}:
        print("Moderate:", categories["Moderate"])
    if categories["Scarce"] != {}:
        print("Scarce:", categories["Scarce"])


def ft_sort(args: dict[str: int], keys: list[str]) -> list[str]:
    i = 0
    for type1 in keys:
        j = 0
        for type2 in keys:
            if args[type2] < args[type1]:
                x = keys[i]
                keys[i] = keys[j]
                keys[j] = x
            j += 1
        i += 1
    return keys


def parse(args: list[str]) -> dict[str: int]:
    to_return = {}
    for t in args:
        t = t.split(":")
        if len(t) > 2 or len(t) == 1:
            raise ValueError("Usage: python3 ft_inventory_system.py"
                             " <item>:<value> ...")
        n = int(t[1])
        if n < 0:
            raise ValueError("Values cannot be negative!")
        to_return.update({t[0]: n})
    return to_return


def main() -> None:
    if len(sys.argv) == 1:
        print("No items provided. Usage: "
              "python3 ft_inventory_system.py <item>:<value> ...")
    else:
        print("=== Inventory System Analysis ===")
        try:
            args = parse(sys.argv[1:])
            total_items = 0
            keys = [key for key in args.keys()]
            for v in args.values():
                total_items += v
            print("Total items in inventory:", total_items)
            total_types = len(keys)
            print(f"Unique item types: {total_types}\n")
            print("=== Current Inventory ===")
            keys = ft_sort(args, keys)
            for type in keys:
                percentage = args[type] / total_items * 100
                if args[type] > 1 or args[type] == 0:
                    print(f"{type}: {args[type]} units ({percentage:.1f}%)")
                else:
                    print(f"{type}: {args[type]} unit ({percentage:.1f}%)")
            print()
            print("=== Inventory Statistics ===")
            if args[keys[0]] > 1 or args[keys[0]] == 0:
                print(f"Most abundant: {keys[0]} ({args.get(keys[0])} units)")
            else:
                print(f"Most abundant: {keys[0]} ({args.get(keys[0])} unit)")
            if args[keys[-1]] > 1 or args[keys[-1]] == 0:
                print(f"Least abundant: {keys[-1]} ({args[keys[-1]]} units)")
            else:
                print(f"Least abundant: {keys[-1]} ({args[keys[-1]]} unit)")
            print("\n=== Item Categories ===")
            set_categories(args)
            print("\n=== Dictionary Properties Demo ===")
            print("Dictionary keys:", end="")
            i = 0
            for key in args.keys():
                if i == 0:
                    print(f" {key}", end="")
                else:
                    print(f", {key}", end="")
                i += 1
            print("\nDictionary values:", end="")
            i = 0
            for value in args.values():
                if i == 0:
                    print(f" {value}", end="")
                else:
                    print(f", {value}", end="")
                i += 1
            print()
            if 'sword' in args:
                print("Sample lookup - 'sword' in inventory: True")
            else:
                print("Sample lookup - 'sword' in inventory: False")
        except Exception as e:
            print(f"{e.__class__.__name__} occured: {e}")


main()
