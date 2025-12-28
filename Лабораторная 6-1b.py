def task1b(prices):
    if len(prices) < 2:
        return 0

    min_price = prices[0]
    max_profit_val = 0

    for price in prices[1:]:
        if price < min_price:
            min_price = price
        else:
            profit = price - min_price
            if profit > max_profit_val:
                max_profit_val = profit

    return max_profit_val

def main():
    user_input = input("Введите цены акций через запятую: ").strip()
    if not user_input:
        print(0)
        return

    try:
        prices = [int(x.strip()) for x in user_input.split(',')]
    except ValueError:
        print("Ошибка: введите целые числа, разделённые запятыми.")
        return

    result = task1b(prices)
    print(result)

if __name__ == "__main__":
    main()