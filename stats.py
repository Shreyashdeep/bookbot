def count_words(text):
    words= text.split()
    return len(words)

def count_char(text):
    new_dict={}
    for c in text:
        lowered= c.lower()
        if lowered in new_dict:
            new_dict[lowered] +=1
        else:
            new_dict[lowered]= 1        
    return new_dict


def sort_on(d):
    return d["num"]


def chars_dict_to_sorted_list(num_chars_dict):
    sorted_list = []
    for ch in num_chars_dict:
        sorted_list.append({"char": ch, "num": num_chars_dict[ch]})
    sorted_list.sort(reverse=True, key=sort_on)
    return sorted_list
