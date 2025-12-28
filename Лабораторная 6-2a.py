def main():
    n = int(input().strip())
    latin_to_english = {}

    for _ in range(n):
        line = input().strip()
        parts = line.split(" - ")
        english_word = parts[0]
        latin_words_str = parts[1]
        latin_words = latin_words_str.split(", ")

        for latin_word in latin_words:
            if latin_word not in latin_to_english:
                latin_to_english[latin_word] = []
            latin_to_english[latin_word].append(english_word)

    sorted_latin_words = sorted(latin_to_english.keys())

    print(len(sorted_latin_words))
    for latin_word in sorted_latin_words:
        english_translations = sorted(latin_to_english[latin_word])
        translations_str = ", ".join(english_translations)
        print(f"{latin_word} - {translations_str}")

if __name__ == "__main__":
    main()