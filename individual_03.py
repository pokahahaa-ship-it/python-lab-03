if __name__ == "__main__":
    sentence = input("Введите предложение: ")
    letter = input("Введите букву для вставки: ")

    last_i_index = sentence.rfind('и')

    if last_i_index == -1:
        print(f"Результат: {repr(sentence)}")
        print("Вставка невозможна")
    else:
        new_sentence = sentence[:last_i_index] + letter + sentence[last_i_index:]
        print(f"Результат: {repr(new_sentence)}")