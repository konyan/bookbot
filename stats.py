def get_num_words(content):
    return len(content.split())


def count_characters(content):
    char_counts = {}

    for char in content:
        lower_char = char.lower()
        if lower_char in char_counts:
            char_counts[lower_char] += 1
        else:
            char_counts[lower_char] = 1

    return char_counts


def sorted_char_counts(char_dict):
    list_of_dicts = []
    for char, count in char_dict.items():
        if char.isalpha():
            new_dict = {
                "char": char,
                "num": count
            }

            list_of_dicts.append(new_dict)

    list_of_dicts.sort(reverse=True, key=lambda d: d['num'])
    return list_of_dicts
