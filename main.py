from classroom_catalog.models import Classroom
from classroom_catalog.catalog import Catalog
from classroom_catalog.storage import save, load
from classroom_catalog.errors import CatalogError


def print_menu()->None:
    print("КАТАЛОГ АУДИТОРИЙ")
    print("1. добавить аудиторию")
    print("2. удалить аудиторию")
    print("3. найти аудиторию по id")
    print("4. найти аудиторию по названию")
    print("5. найти аудиторию по категории")
    print("6. вывести все аудитории")
    print("7. количество аудиторий")
    print("8.проверить наличие аудитории")
    print("9. сохранить каталог в json")
    print("10. загрузить каталог из json")
    print("0. выход")



def input_room() -> Classroom:
    item_id = input("Введите номер аудитории: ")
    name = input("Введите название: ")
    category = input("Введите категорию: ")
    year = int(input("Введите год: "))
    floor = int(input("Введите этаж: "))
    capacity = int(input("Введите вместимость: "))
    answer = input("Аудитория занята? (1-да, 0-нет): ").strip()
    if answer == "1":
        occupied = True
    elif answer == "0":
        occupied = False
    else:
        raise ValueError("Введите 1 или 0")
    return Classroom(item_id, name, category, year, floor, capacity, occupied)


def main() -> None:
    catalog = Catalog()
    while True:
        print_menu()
        choice = input('выберите действие:')
        try:
            match choice:
                case '0':
                    break
                case '1':
                    room = input_room()
                    catalog.add(room)
                    print('аудитория добавлена')
                    
                case '2':
                    room = input("введите id:")
                    catalog.remove(room)
                    print('аудитория удалена')
                    
                case '3':
                    room = input("введите id:")
                    print(catalog.get(room))

                    
                case '4':
                    room = input("введите название:")
                    print(catalog.find_by_name(room))
                    
                case '5':
                    room = input("введите категорию:")
                    print(catalog.find_by_category(room))
                    
                case '6':
                    print(list(catalog))
                    
                case '7':
                    print(len(catalog))
                    
                case '8':
                    room = input("введите id ")
                    if room in catalog: print("аудитория в каталоге")
                    else: print("аудитории нет в каталоге")
                    
                case '9':
                    path = input("введите имя файла: ")
                    save(catalog, path)
                    print("каталог сохранён")

                case '10':
                    path = input("введите имя файла: ")
                    load(catalog, path)
                    print("каталог загружен")
                case _:
                    print("неизвестная команда")
        except(CatalogError, ValueError, OSError) as error:
            print("ошибка", error)

if __name__ == "__main__":
    main()