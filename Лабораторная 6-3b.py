def main():
    n = int(input().strip())

    if n > 0:
        FirstStudLang = set()
        NumLang = int(input().strip())
        for _ in range(NumLang):
            FirstStudLang.add(input().strip())

        CommonLang = FirstStudLang.copy()
        AllLang = FirstStudLang.copy()
    else:
        CommonLang = set()
        AllLang = set()

    for i in range(1, n):
        NumLang = int(input().strip())
        StudLang = set()
        for _ in range(NumLang):
            StudLang.add(input().strip())

        CommonLang &= StudLang
        AllLang |= StudLang

    CommonSort = sorted(CommonLang)
    AllSort = sorted(AllLang)

    print(len(CommonSort))
    for lang in CommonSort:
        print(lang)

    print(len(AllSort))
    for lang in AllSort:
        print(lang)

if __name__ == "__main__":
    main()