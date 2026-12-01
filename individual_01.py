if __name__ == "__main__":
    text = input("Введите предложение: ")
    
    result = ""
    for char in text:
        if char == 'м' or char == 'н':
            result += char
            
    if result:
        print(f"Результат: {repr(result)}")
    else:
        print("Не найдено")