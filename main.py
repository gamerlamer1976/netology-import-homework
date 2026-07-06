from datetime import datetime
# Абсолютные импорты функций из наших пакетов
from application.salary import calculate_salary
from application.db.people import get_employees
# Импорт стороннего пакета для цвета текста
from colorama import init, Fore, Style


def main():
    # Инициализация colorama (автосброс цвета после вывода)
    init(autoreset=True)

    # Пункт 3: Вывод текущей даты
    current_date = datetime.now().strftime('%Y-%m-%d %H:%M:%S')
    print(Fore.YELLOW + Style.BRIGHT + f"Текущая дата и время: {current_date}")

    # Пункт 2: Вызов импортированных функций
    print(Fore.CYAN + "--- Старт программы Бухгалтерия ---")
    calculate_salary()
    get_employees()
    print(Fore.CYAN + "--- Завершение работы ---")


# Конструкция для защиты от исполнения при импорте
if __name__ == '__main__':
    main()
