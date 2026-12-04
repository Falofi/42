import sys


def parse_inventory() -> dict[str, int]:
    inventory: dict[str, int] = {}
    for arg in sys.argv[1:]:
        try:
            name, qty = arg.split(':')
        except ValueError:
            print(f"Error - invalid parameter '{arg}'")
            continue
        if name in inventory:
            print(f"Redundant item '{name}' - discarding")
            continue
        try:
            amount = int(qty)
        except ValueError as e:
            print(f"Quantity error for '{name}': {e}")
            continue
        else:
            inventory[name] = amount
    return inventory


def main() -> None:
    print("=== Inventory System Analysis ===")
    inventory = parse_inventory()
    if not inventory:
        print("Inventory is empty")
        return
    total = sum(inventory.values())
    print(f"Got inventory: {inventory}")
    print(f"Item list: {list(inventory.keys())}")
    print(f"Total quantity of the {len(inventory)} items: {total}")
    if total != 0:
        for name in inventory:
            percent = round(inventory[name] / total * 100, 1)
            print(f"Item {name} represents {percent}%")
    else:
        print("No items in inventory")
        return
    best_name = list(inventory.keys())[0]
    for name in inventory:
        if inventory[name] > inventory[best_name]:
            best_name = name
    print(f"Item most abundant: {best_name} "
          f"with quantity {inventory[best_name]}")
    worst_name = list(inventory.keys())[0]
    for name in inventory:
        if inventory[name] < inventory[worst_name]:
            worst_name = name
    print(f"Item least abundant: {worst_name} "
          f"with quantity {inventory[worst_name]}")
    inventory["magic_item"] = 1
    print(f"Updated inventory: {inventory}")


if __name__ == "__main__":
    main()
