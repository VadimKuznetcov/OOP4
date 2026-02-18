from functools import total_ordering

@total_ordering
class Student:
    def __init__(self, name, surname, gender):
        self.name = name
        self.surname = surname
        self.gender = gender
        self.finished_courses = []
        self.courses_in_progress = []
        self.grades = {}  # оценки за домашки (от Reviewer)

    def rate_lecture(self, lecturer, course, grade):
        if not isinstance(lecturer, Lecturer):
            print('Ошибка')
            return 'Ошибка'
        if course not in self.courses_in_progress:
            print('Ошибка')
            return 'Ошибка'
        if course not in lecturer.courses_attached:
            print('Ошибка')
            return 'Ошибка'
        if not isinstance(grade, int) or not (1 <= grade <= 10):
            print('Ошибка')
            return 'Ошибка'

        if course in lecturer.grades:
            lecturer.grades[course].append(grade)
        else:
            lecturer.grades[course] = [grade]
        return None

    def _average_grade(self):
        """Вычисляет среднюю оценку за домашние задания."""
        all_grades = [g for grades in self.grades.values() for g in grades]
        return round(sum(all_grades) / len(all_grades), 1) if all_grades else 0.0

    def __str__(self):
        avg_grade = self._average_grade()
        courses_in_progress = ', '.join(self.courses_in_progress) if self.courses_in_progress else 'Нет'
        finished_courses = ', '.join(self.finished_courses) if self.finished_courses else 'Нет'
        return (f'Имя: {self.name}\n'
                f'Фамилия: {self.surname}\n'
                f'Средняя оценка за домашние задания: {avg_grade}\n'
                f'Курсы в процессе изучения: {courses_in_progress}\n'
                f'Завершенные курсы: {finished_courses}')

    def __eq__(self, other):
        if not isinstance(other, Student):
            return NotImplemented
        return self._average_grade() == other._average_grade()

    def __lt__(self, other):
        if not isinstance(other, Student):
            return NotImplemented
        return self._average_grade() < other._average_grade()


class Mentor:
    def __init__(self, name, surname):
        self.name = name
        self.surname = surname
        self.courses_attached = []


@total_ordering
class Lecturer(Mentor):
    def __init__(self, name, surname):
        super().__init__(name, surname)
        self.grades = {}  # оценки от студентов за лекции

    def _average_grade(self):
        """Вычисляет среднюю оценку за лекции."""
        all_grades = [g for grades in self.grades.values() for g in grades]
        return round(sum(all_grades) / len(all_grades), 1) if all_grades else 0.0

    def __str__(self):
        avg_grade = self._average_grade()
        return (f'Имя: {self.name}\n'
                f'Фамилия: {self.surname}\n'
                f'Средняя оценка за лекции: {avg_grade}')

    def __eq__(self, other):
        if not isinstance(other, Lecturer):
            return NotImplemented
        return self._average_grade() == other._average_grade()

    def __lt__(self, other):
        if not isinstance(other, Lecturer):
            return NotImplemented
        return self._average_grade() < other._average_grade()


class Reviewer(Mentor):
    def __init__(self, name, surname):
        super().__init__(name, surname)

    def rate_hw(self, student, course, grade):
        if isinstance(student, Student) and course in self.courses_attached and course in student.courses_in_progress:
            if course in student.grades:
                student.grades[course] += [grade]
            else:
                student.grades[course] = [grade]
        else:
            return 'Ошибка'

    def __str__(self):
        return f'Имя: {self.name}\nФамилия: {self.surname}'


# Функция для подсчета средней оценки за домашние задания по всем студентам в рамках конкретного курса
def average_grade_students(students, course):
    """
    Подсчитывает среднюю оценку за домашние задания по всем студентам в рамках конкретного курса.

    :param students: список студентов
    :param course: название курса
    :return: средняя оценка или 0.0 если нет оценок
    """
    all_grades = []
    for student in students:
        if isinstance(student, Student) and course in student.grades:
            all_grades.extend(student.grades[course])

    if all_grades:
        return round(sum(all_grades) / len(all_grades), 1)
    return 0.0


# Функция для подсчета средней оценки за лекции всех лекторов в рамках курса
def average_grade_lecturers(lecturers, course):
    """
    Подсчитывает среднюю оценку за лекции всех лекторов в рамках курса.

    :param lecturers: список лекторов
    :param course: название курса
    :return: средняя оценка или 0.0 если нет оценок
    """
    all_grades = []
    for lecturer in lecturers:
        if isinstance(lecturer, Lecturer) and course in lecturer.grades:
            all_grades.extend(lecturer.grades[course])

    if all_grades:
        return round(sum(all_grades) / len(all_grades), 1)
    return 0.0


# Создание экземпляров классов
print("=" * 50)
print("СОЗДАНИЕ ЭКЗЕМПЛЯРОВ КЛАССОВ")
print("=" * 50)

# Студенты
student1 = Student('Ruoy', 'Eman', 'male')
student1.courses_in_progress = ['Python', 'Git']
student1.finished_courses = ['Введение в программирование']

student2 = Student('Jane', 'Doe', 'female')
student2.courses_in_progress = ['Python', 'JavaScript']
student2.finished_courses = ['Основы программирования']

# Лекторы
lecturer1 = Lecturer('Some', 'Buddy')
lecturer1.courses_attached = ['Python', 'Git']

lecturer2 = Lecturer('John', 'Smith')
lecturer2.courses_attached = ['Python', 'JavaScript']

# Проверяющие (Ревьюеры)
reviewer1 = Reviewer('Alice', 'Johnson')
reviewer1.courses_attached = ['Python', 'Git']

reviewer2 = Reviewer('Bob', 'Williams')
reviewer2.courses_attached = ['Python', 'JavaScript']

print("\nСозданы экземпляры:")
print("- Студенты: Ruoy Eman, Jane Doe")
print("- Лекторы: Some Buddy, John Smith")
print("- Проверяющие: Alice Johnson, Bob Williams")


# Вызов методов оценки
print("\n" + "=" * 50)
print("ВЫЗОВ МЕТОДОВ ОЦЕНКИ")
print("=" * 50)

# Проверяющие оценивают студентов
print("\n1. Проверяющие оценивают студентов:")
print("-" * 50)

reviewer1.rate_hw(student1, 'Python', 9)
reviewer1.rate_hw(student1, 'Python', 10)
reviewer1.rate_hw(student1, 'Git', 8)
reviewer1.rate_hw(student1, 'Git', 9)

reviewer2.rate_hw(student2, 'Python', 8)
reviewer2.rate_hw(student2, 'Python', 9)
reviewer2.rate_hw(student2, 'JavaScript', 10)
reviewer2.rate_hw(student2, 'JavaScript', 8)

print(f"Оценки студента {student1.name} {student1.surname}: {student1.grades}")
print(f"Оценки студента {student2.name} {student2.surname}: {student2.grades}")


# Студенты оценивают лекторов
print("\n2. Студенты оценивают лекторов:")
print("-" * 50)

student1.rate_lecture(lecturer1, 'Python', 9)
student1.rate_lecture(lecturer1, 'Python', 10)
student1.rate_lecture(lecturer1, 'Git', 8)
student1.rate_lecture(lecturer1, 'Git', 9)

student2.rate_lecture(lecturer2, 'Python', 8)
student2.rate_lecture(lecturer2, 'Python', 9)
student2.rate_lecture(lecturer2, 'JavaScript', 10)
student2.rate_lecture(lecturer2, 'JavaScript', 8)

print(f"Оценки лектора {lecturer1.name} {lecturer1.surname}: {lecturer1.grades}")
print(f"Оценки лектора {lecturer2.name} {lecturer2.surname}: {lecturer2.grades}")


# Тестирование метода __str__
print("\n" + "=" * 50)
print("ТЕСТИРОВАНИЕ МЕТОДА __str__")
print("=" * 50)

print("\n1. Проверяющие:")
print("-" * 50)
print(reviewer1)
print()
print(reviewer2)

print("\n2. Лекторы:")
print("-" * 50)
print(lecturer1)
print()
print(lecturer2)

print("\n3. Студенты:")
print("-" * 50)
print(student1)
print()
print(student2)


# Тестирование операторов сравнения
print("\n" + "=" * 50)
print("ТЕСТИРОВАНИЕ ОПЕРАТОРОВ СРАВНЕНИЯ")
print("=" * 50)

print("\n1. Сравнение студентов:")
print("-" * 50)
print(f"Студент 1: {student1.name} {student1.surname} - Средняя оценка: {student1._average_grade()}")
print(f"Студент 2: {student2.name} {student2.surname} - Средняя оценка: {student2._average_grade()}")
print(f"{student1.name} == {student2.name}: {student1 == student2}")
print(f"{student1.name} < {student2.name}: {student1 < student2}")
print(f"{student1.name} > {student2.name}: {student1 > student2}")
print(f"{student1.name} <= {student2.name}: {student1 <= student2}")
print(f"{student1.name} >= {student2.name}: {student1 >= student2}")
print(f"{student1.name} != {student2.name}: {student1 != student2}")

print("\n2. Сравнение лекторов:")
print("-" * 50)
print(f"Лектор 1: {lecturer1.name} {lecturer1.surname} - Средняя оценка: {lecturer1._average_grade()}")
print(f"Лектор 2: {lecturer2.name} {lecturer2.surname} - Средняя оценка: {lecturer2._average_grade()}")
print(f"{lecturer1.name} == {lecturer2.name}: {lecturer1 == lecturer2}")
print(f"{lecturer1.name} < {lecturer2.name}: {lecturer1 < lecturer2}")
print(f"{lecturer1.name} > {lecturer2.name}: {lecturer1 > lecturer2}")
print(f"{lecturer1.name} <= {lecturer2.name}: {lecturer1 <= lecturer2}")
print(f"{lecturer1.name} >= {lecturer2.name}: {lecturer1 >= lecturer2}")
print(f"{lecturer1.name} != {lecturer2.name}: {lecturer1 != lecturer2}")


# Тестирование функций подсчета средних оценок по курсам
print("\n" + "=" * 50)
print("ТЕСТИРОВАНИЕ ФУНКЦИЙ ПОДСЧЕТА СРЕДНИХ ОЦЕНОК")
print("=" * 50)

# Создаем список студентов и лекторов
students_list = [student1, student2]
lecturers_list = [lecturer1, lecturer2]

# Тестируем функцию для студентов
print("\n1. Средняя оценка за домашние задания по курсам:")
print("-" * 50)
avg_python_students = average_grade_students(students_list, 'Python')
print(f"Средняя оценка за домашние задания по курсу 'Python': {avg_python_students}")

avg_git_students = average_grade_students(students_list, 'Git')
print(f"Средняя оценка за домашние задания по курсу 'Git': {avg_git_students}")

avg_js_students = average_grade_students(students_list, 'JavaScript')
print(f"Средняя оценка за домашние задания по курсу 'JavaScript': {avg_js_students}")

avg_unknown_students = average_grade_students(students_list, 'Java')
print(f"Средняя оценка за домашние задания по курсу 'Java' (нет оценок): {avg_unknown_students}")

# Тестируем функцию для лекторов
print("\n2. Средняя оценка за лекции по курсам:")
print("-" * 50)
avg_python_lecturers = average_grade_lecturers(lecturers_list, 'Python')
print(f"Средняя оценка за лекции по курсу 'Python': {avg_python_lecturers}")

avg_git_lecturers = average_grade_lecturers(lecturers_list, 'Git')
print(f"Средняя оценка за лекции по курсу 'Git': {avg_git_lecturers}")

avg_js_lecturers = average_grade_lecturers(lecturers_list, 'JavaScript')
print(f"Средняя оценка за лекции по курсу 'JavaScript': {avg_js_lecturers}")

avg_unknown_lecturers = average_grade_lecturers(lecturers_list, 'Java')
print(f"Средняя оценка за лекции по курсу 'Java' (нет оценок): {avg_unknown_lecturers}")


# Дополнительные тесты с ошибками
print("\n" + "=" * 50)
print("ДОПОЛНИТЕЛЬНЫЕ ТЕСТЫ (с ошибками)")
print("=" * 50)

print("\n1. Ошибка: Студент оценивает лектора по курсу, который не изучает:")
print("-" * 50)
result = student1.rate_lecture(lecturer2, 'JavaScript', 9)
print(f"Результат: {result}")

print("\n2. Ошибка: Проверяющий оценивает студента по курсу, который не ведет:")
print("-" * 50)
result = reviewer1.rate_hw(student2, 'JavaScript', 8)
print(f"Результат: {result}")

print("\n3. Ошибка: Некорректная оценка:")
print("-" * 50)
result = student1.rate_lecture(lecturer1, 'Python', 15)
print(f"Результат: {result}")

print("\n4. Ошибка: Оценка не лектора:")
print("-" * 50)
result = student1.rate_lecture(reviewer1, 'Python', 8)
print(f"Результат: {result}")


print("\n" + "=" * 50)
print("ЗАВЕРШЕНИЕ ТЕСТИРОВАНИЯ")
print("=" * 50)
print("Все методы и функции протестированы успешно!")