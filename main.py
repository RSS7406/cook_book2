# Открываем файл и читаем его
f = open('recipes.txt', 'r', encoding='utf-8')
lines = f.readlines()
f.close()

# Создаем пустой словарь для кулинарной книги
cook_book = {}

# Обрабатываем строки файла
i = 0
while i < len(lines):
    # Пропускаем пустые строки
    if lines[i].strip() == '':
        i += 1
        continue
    
    # Читаем название блюда
    dish_name = lines[i].strip()
    i += 1
    
    # Читаем количество ингредиентов
    ingredients_count = int(lines[i].strip())
    i += 1
    
    # Читаем сами ингредиенты
    ingredients = []
    for j in range(ingredients_count):
        # Разбиваем строку на части по символу |
        parts = lines[i].split('|')
        ingredient = {
            'ingredient_name': parts[0].strip(),
            'quantity': int(parts[1].strip()),
            'measure': parts[2].strip()
        }
        ingredients.append(ingredient)
        i += 1
    
    # Добавляем блюдо в кулинарную книгу
    cook_book[dish_name] = ingredients

# Выводим результат
print("cook_book = {")
for dish, ingredients in cook_book.items():
    print(f"  '{dish}': [")
    for ing in ingredients:
        print(f"    {{'ingredient_name': '{ing['ingredient_name']}', 'quantity': {ing['quantity']}, 'measure': '{ing['measure']}'}},")
    print("  ],")
print("}")

# Теперь добавляем функцию для второй задачи
def get_shop_list_by_dishes(dishes, person_count):
    shop_list = {}
    
    # Перебираем все блюда из списка
    for dish in dishes:
        # Проверяем, есть ли такое блюдо в книге
        if dish in cook_book:
            # Берем все ингредиенты для этого блюда
            for ingredient in cook_book[dish]:
                name = ingredient['ingredient_name']
                quantity = ingredient['quantity'] * person_count
                measure = ingredient['measure']
                
                # Если ингредиент уже есть в списке - складываем количество
                if name in shop_list:
                    shop_list[name]['quantity'] += quantity
                else:
                    # Если нет - добавляем новый
                    shop_list[name] = {
                        'measure': measure,
                        'quantity': quantity
                    }
        else:
            print(f"Внимание: блюдо '{dish}' не найдено в кулинарной книге!")
    
    return shop_list

# Проверяем работу функции
print("\n" + "="*50)
print("Проверка функции get_shop_list_by_dishes:")
print("="*50)

result = get_shop_list_by_dishes(['Запеченный картофель', 'Омлет'], 2)
print("Для блюд ['Запеченный картофель', 'Омлет'] на 2 персоны:")
print(result)

# Можно проверить и для других блюд
print("\n" + "-"*30)
result2 = get_shop_list_by_dishes(['Утка по-пекински'], 3)
print("Для блюда ['Утка по-пекински'] на 3 персоны:")
print(result2)