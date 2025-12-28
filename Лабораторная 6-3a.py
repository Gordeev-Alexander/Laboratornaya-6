def remove_duplicates(arr):
    repeat = set()
    result = []
    for i in arr:
        if i not in repeat:
            repeat.add(i)
            result.append(i)
    return result

def main():
    Vhodimaya_informaciya = input("Введите элементы массива через пробел: ").strip()
    if not Vhodimaya_informaciya:
        print([])
        return

    elements = Vhodimaya_informaciya.split()

    try:
        numbers = []
        for x in elements:
            numbers.append(int(x))
        result = remove_duplicates(numbers)
        print(result)
    except ValueError:
        result = remove_duplicates(elements)
        print(result)

if __name__ == "__main__":
    main()