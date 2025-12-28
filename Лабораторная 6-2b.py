def main():
    sales = {}

    try:
        while True:
            line = input().strip()
            if not line:
                break

            parts = line.split()
            buyer = parts[0]
            item = parts[1]
            quantity = int(parts[2])

            if buyer not in sales:
                sales[buyer] = {}

            if item not in sales[buyer]:
                sales[buyer][item] = 0
            sales[buyer][item] += quantity
    except EOFError:
        pass

    sorted_buyers = sorted(sales.keys())

    for buyer in sorted_buyers:
        print(f"{buyer}:")
        sorted_items = sorted(sales[buyer].keys())
        for item in sorted_items:
            print(f"  {item} {sales[buyer][item]}")

if __name__ == "__main__":
    main()