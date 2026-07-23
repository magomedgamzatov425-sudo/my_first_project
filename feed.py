posts = []  # список для хранения постов

while True:
    print("\nЧто ты хочешь сделать?")
    print("1 - Добавить пост")
    print("2 - Показать все посты")
    print("3 - Выйти")
    
    choice = input("Твой выбор: ")
    
    if choice == "1":
        text = input("Введите текст поста: ")
        posts.append(text)
        print("Пост добавлен!")
    
    elif choice == "2":
        if len(posts) == 0:
            print("Пока нет постов. Добавь первый!")
        else:
            print("\n--- Ваши посты ---")
            for i in range(len(posts)):
                print(str(i + 1) + ". " + posts[i])
            print("--- Конец постов ---")
    
    elif choice == "3":
        print("До свидания!")
        break
    
    else:
        print("Неверный выбор. Попробуй ещё раз.")