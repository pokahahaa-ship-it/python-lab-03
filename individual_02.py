if __name__ == "__main__":
    text = input("Введите последовательность слов: ")
    
    words = text.split()
    
    bad_words = []
    for word in words:
        word_lower = word.lower()
        if "жы" in word_lower or "шы" in word_lower:
            bad_words.append(word)
            
    if bad_words:
        print(" ".join(bad_words))
    else:
        print("Ошибок нет")