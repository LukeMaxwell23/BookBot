def word_count(text):
    words = text.split()
    wordcount = len(words)
    return wordcount

def char_count(text):
    char = {}
    for c in text:
        lower = c.lower()
        if lower in char:
            char[lower] = char[lower] + 1
        else:
            char[lower] = 1
    return char

def char_list(text):
    charlist = []
    counts = char_count(text)

    for i in counts:
        num = counts[i]
        charlist.append({"char": i,"num": num})

    charlist.sort(reverse=True,key=sort_on)
    return charlist 
        
def sort_on(item):
    return item["num"]

    

