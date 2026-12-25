def number_of_words(text):
    words = text.split()
    return len(words)

def lowercase(word: str) -> dict[str, int]:
    numberof = {}
    lower = word.lower()
    for letter in lower:
        if letter in numberof:
            numberof[letter] = numberof[letter] + 1
        else:
            numberof[letter] = 1
    return numberof

def sort_on(item: tuple[str, int]):
    return item[1]

def chars_dict_to_sorted_list(chars_dict: dict[str, int]):
    chars = []
    for symbols in chars_dict:
        chars.append((symbols, chars_dict[symbols]))
    great_to_least = sorted(chars, reverse=True, key=sort_on)
    return great_to_least
