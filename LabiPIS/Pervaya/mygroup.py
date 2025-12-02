groupmates = [
    {
        "name": "Александр",
        "surname": "Иванов",
        "exams": ["Информатика", "ЭЭиС", "Web"],
        "marks": [4, 3, 5]
    },
    {
        "name": "Иван",
        "surname": "Петров",
        "exams": ["История", "АиГ", "КТП"],
        "marks": [4, 4, 4]
    },
    {
        "name": "Кирилл",
        "surname": "Смирнов",
        "exams": ["Философия", "ИС", "КТП"],
        "marks": [5, 5, 5]
    }
]
def print_students(students):
    print(u"Имя".ljust(15), u"Фамилия".ljust(10), u"Экзамены".ljust(30), u"Оценки".ljust(20))
    for student in students:
        print(student["name"].ljust(15), student["surname"].ljust(10), str(student["exams"]).ljust(30), str(student["marks"]).ljust(20))
print_students(groupmates)
def calculate_average_mark(marks):
    """Вычисляет средний балл по списку оценок."""
    if not marks:
        return 0
    return sum(marks) / len(marks)


def print_students(students):
    """Выводит список студентов в форматированном виде, включая средний балл."""
    print("\n--- Список студентов ---")
    print(u"Имя".ljust(15), u"Фамилия".ljust(10), u"Экзамены".ljust(30), u"Оценки".ljust(20), u"Средний балл")
    
    for student in students:
        avg_mark = calculate_average_mark(student["marks"])
        print(
            student["name"].ljust(15), 
            student["surname"].ljust(10), 
            str(student["exams"]).ljust(30), 
            str(student["marks"]).ljust(20),
            f"{avg_mark:.2f}"
        )
    print("------------------------\n")


def filter_students_by_average(students, min_avg_mark):
    """
    Фильтрует список студентов, возвращая только тех, чей средний балл выше min_avg_mark.
    """
    filtered_list = []
    for student in students:
        avg_mark = calculate_average_mark(student["marks"])
        if avg_mark > min_avg_mark:
            filtered_list.append(student)
    return filtered_list

try:
   
    print("Текущий список студентов и их баллы:")
    print_students(groupmates)
    
  
    threshold_input = input("Введите минимальный средний балл для фильтрации (например, 4.2): ")
    min_avg_mark = float(threshold_input)

    
    top_students = filter_students_by_average(groupmates, min_avg_mark)

    
    if top_students:
        print(f"Студенты со средним баллом выше {min_avg_mark}:")
        print_students(top_students)
    else:
        print(f"Ни один студент не имеет среднего балла выше {min_avg_mark}.")

except ValueError:
    print("Ошибка ввода: Вы ввели не число. Пожалуйста, введите числовое значение для балла.")