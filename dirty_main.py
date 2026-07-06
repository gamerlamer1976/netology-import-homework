# Импорт всех функций из модулей с помощью *
from application.salary import *
from application.db.people import *

if __name__ == '__main__':
    print("Запуск из dirty_main.py:")
    calculate_salary()
    get_employees()
