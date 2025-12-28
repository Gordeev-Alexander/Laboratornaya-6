def valid(s):
    otkritie_scobki = {'(', '{', '['}

    map_scobok = {
        ')': '(',
        '}': '{',
        ']': '['
    }

    stack = []

    for char in s:
        if char in otkritie_scobki:
            stack.append(char)
        else:
            if not stack:
                return False
            if stack.pop() != map_scobok[char]:
                return False

    return len(stack) == 0

def main():
    s = input().strip()
    result = valid(s)
    print(result)

if __name__ == "__main__":
    main()