def count_words(text):
    return len(text.split())

def count_characters(text):
    char_counts = {}
    for char in text.lower():
        if char in char_counts:
            char_counts[char] += 1
        else:
            char_counts[char] = 1
    return char_counts

def sort(d):
    sorted_items = sorted(d.items(), key=lambda item: item[1], reverse=True)
    return [{"char": char, "count": count} for char, count in sorted_items]