def task1c(heights):
    left = 0
    right = len(heights) - 1
    max_area_val = 0

    while left < right:
        width = right - left
        height = min(heights[left], heights[right])
        area = width * height
        max_area_val = max(max_area_val, area)

        if heights[left] < heights[right]:
            left += 1
        else:
            right -= 1

    return max_area_val

def main():
    user_input = input("Введите высоты линий через запятую: ").strip()
    if not user_input:
        print(0)
        return

    try:
        heights = [int(x.strip()) for x in user_input.split(',')]
    except ValueError:
        print("Ошибка: введите положительные целые числа, разделённые запятыми.")
        return

    result = task1c(heights)
    print(result)

if __name__ == "__main__":
    main()