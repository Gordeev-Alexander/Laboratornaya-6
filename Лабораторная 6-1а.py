def task1a(nums):
    if len(nums) <= 1:
        return [nums[:]]

    result = []
    for i in range(len(nums)):
        current = nums[i]
        remaining = nums[:i] + nums[i + 1:]
        for perm in task1a(remaining):
            result.append([current] + perm)

    return result

def main():
    user_input = input("Введите числа через пробел: ").strip()
    if not user_input:
        print("Список пуст.")
        return

    try:
        numbers = list(map(int, user_input.split()))
    except ValueError:
        print("Ошибка: введите только целые числа, разделённые пробелами.")
        return

    perms = task1a(numbers)
    print(perms)

if __name__ == "__main__":
    main()