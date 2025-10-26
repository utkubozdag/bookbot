def count_words(text):
   return len(text.split())

def count_characters(text):
    characters = set(text)
    d = {}
    for character in characters:
        if character not in d:
            d[character] = text.lower().count(character)
    return d

def sort_on(items):
    return items["num"]

def chars_dict_to_sorted_list(text):
    d = count_characters(text)
    list_of_d = []

    for i in d:
        list_of_d.append({"char": i, "num": d[i]})
    list_of_d.sort(reverse=True, key=sort_on)
    return list_of_d