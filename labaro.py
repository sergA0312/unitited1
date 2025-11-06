# class EmployeeSkills:
#     """
#     Класс для управления навыками сотрудников.
#     Хранит данные в словаре: {имя_сотрудника: [список_навыков]}
#     """
    
#     def __init__(self):
#         """Инициализация пустой базы сотрудников"""
#         self.employees = {}  # словарь: str -> list[str]
#         print("Система навыков сотрудников запущена!")

#     def add_employee(self, name: str):
#         """Добавляет нового сотрудника, если его ещё нет"""
#         name = name.strip().title()
#         if not name:
#             print("Ошибка: имя не может быть пустым!")
#             return False
            
#         if name not in self.employees:
#             self.employees[name] = []
#             print(f"Сотрудник {name} добавлен в систему.")
#             return True
#         else:
#             print(f"Сотрудник {name} уже есть в системе.")
#             return False

#     def add_skill(self, name: str, skill: str):
#         """Добавляет навык сотруднику"""
#         name = name.strip().title()
#         skill = skill.strip().lower().capitalize()
        
#         if not name or not skill:
#             print("Ошибка: имя и навык обязательны!")
#             return False
            
#         # Автоматически создаём сотрудника, если его нет
#         if name not in self.employees:
#             self.add_employee(name)
            
#         if skill in self.employees[name]:
#             print(f"Навык '{skill}' уже есть у {name}.")
#             return False
#         else:
#             self.employees[name].append(skill)
#             print(f"Навык '{skill}' добавлен для {name}.")
#             return True

#     def get_skills(self, name: str):
#         """Показывает все навыки сотрудника"""
#         name = name.strip().title()
#         if name in self.employees:
#             skills = self.employees[name]
#             if skills:
#                 print(f"\nНавыки сотрудника {name}:")
#                 for i, skill in enumerate(skills, 1):
#                     print(f"  {i}. {skill}")
#                 return skills
#             else:
#                 print(f"{name} пока не имеет навыков.")
#                 return []
#         else:
#             print(f"Сотрудник {name} не найден.")
#             return None

#     def get_all_employees(self):
#         """Выводит всех сотрудников и их навыки"""
#         if not self.employees:
#             print("База сотрудников пуста.")
#             return
            
#         print("\nВсе сотрудники и их навыки:")
#         print("-" * 50)
#         for name, skills in self.employees.items():
#             count = len(skills)
#             print(f"{name}: {count} навык(ов)")
#             for skill in skills:
#                 print(f"   → {skill}")
#         print("-" * 50)

#     def search_by_skill(self, skill: str):
#         """Ищет всех, кто владеет навыком"""
#         skill = skill.strip().lower().capitalize()
#         found = []
#         for name, skills in self.employees.items():
#             if skill in skills:
#                 found.append(name)
                
#         if found:
#             print(f"\nНавык '{skill}' есть у:")
#             for name in found:
#                 print(f"  • {name}")
#         else:
#             print(f"Никто не владеет навыком '{skill}'")
#         return found


# # ДЕМОНСТРАЦИЯ — запусти и покажи преподу!
# if __name__ == "__main__":
#     hr = EmployeeSkills()
    
#     # Добавляем сотрудников и навыки
#     hr.add_skill("Анна Иванова", "Python")
#     hr.add_skill("Анна Иванова", "SQL")
#     hr.add_skill("Анна Иванова", "Git")
    
#     hr.add_skill("Пётр Сидоров", "Java")
#     hr.add_skill("Пётр Сидоров", "Docker")
#     hr.add_skill("Пётр Сидоров", "Python")
    
#     hr.add_skill("Мария Кузнецова", "HTML")
#     hr.add_skill("Мария Кузнецова", "CSS")
    
#     # Смотрим
#     hr.get_skills("Анна Иванова")
#     hr.get_all_employees()
    
#     # Бонус: поиск по навыку
#     hr.search_by_skill("Python")


# Task 2
# from abc import ABC, abstractmethod
# from typing import List


# # 1. АБСТРАКТНЫЙ БАЗОВЫЙ КЛАСС
# class EducationalInstitution(ABC):
#     """Абстрактное учебное заведение — общий интерфейс"""
    
#     def __init__(self, name: str, city: str):
#         self.name = name.strip().title()
#         self.city = city.strip().title()
    
#     @abstractmethod
#     def get_info(self) -> str:
#         """Каждое заведение ПООБЯЗАНО рассказать о себе"""
#         pass
    
#     # Общий метод — можно вызывать у всех
#     def get_address(self) -> str:
#         return f"{self.city}, ул. Учёбы, д. 42"
    
#     def __str__(self) -> str:
#         return f"{self.__class__.__name__}: {self.name}"


# # 2. ДОЧЕРНИЕ КЛАССЫ
# class School(EducationalInstitution):
#     """Школа — реализует свой get_info"""
    
#     def __init__(self, name: str, city: str, classes: int, director: str):
#         super().__init__(name, city)          # НАСЛЕДОВАНИЕ КОНСТРУКТОРА
#         self.classes = classes
#         self.director = director.strip().title()
    
#     def get_info(self) -> str:
#         return (f"Школа «{self.name}»\n"
#                 f"Город: {self.city}\n"
#                 f"Классов: {self.classes}\n"
#                 f"Директор: {self.director}\n"
#                 f"Адрес: {self.get_address()}")


# class University(EducationalInstitution):
#     """Университет — своя логика"""
    
#     def __init__(self, name: str, city: str, faculties: int, rector: str):
#         super().__init__(name, city)
#         self.faculties = faculties
#         self.rector = rector.strip().title()
    
#     def get_info(self) -> str:
#         return (f"Университет «{self.name}»\n"
#                 f"Город: {self.city}\n"
#                 f"Факультетов: {self.faculties}\n"
#                 f"Ректор: {self.rector}\n"
#                 f"Адрес: {self.get_address()}")


# # 3. ДЕМОНСТРАЦИЯ ПОЛИМОРФИЗМА
# def show_all_institutions(institutions: List[EducationalInstitution]):
#     """ОДИН метод — РАБОТАЕТ с ЛЮБЫМИ заведениями"""
#     print("=" * 50)
#     print("СПИСОК УЧЕБНЫХ ЗАВЕДЕНИЙ".center(50))
#     print("=" * 50)
#     for inst in institutions:
#         print(inst)                     # __str__ из базового
#         print(inst.get_info())         # ПОЛИМОРФНЫЙ вызов!
#         print("-" * 50)


# # 4. ТЕСТОВЫЙ ЗАПУСК
# if __name__ == "__main__":
#     # Создаём коллекцию из РАЗНЫХ объектов
#     places = [
#         School("Гимназия №1", "Бишкек", 11, "Иванов Пётр Сергеевич"),
#         University("КНУ им. Ж. Баласагына", "Бишкек", 14, "Проф. Садыков А."),
#         School("Лицей №42", "Ош", 9, "Кубатова Айгуль"),
#         University("АУЦА", "Бишкек", 7, "Dr. Andrew Wachtel")
#     ]
    
#     # ПОЛИМОРФИЗМ В ДЕЙСТВИИ!
#     show_all_institutions(places)


# Task 3
# class CarFleet:
#     """
#     Система управления автопарком
#     ▶ Приватный список __cars
#     ▶ Инкапсуляция
#     ▶ @classmethod + @staticmethod
#     """
    
#     __cars = []  # ← ПРИВАТНЫЙ атрибут (name mangling)

#     def __init__(self, fleet_name="Мой Автопарк"):
#         self.fleet_name = fleet_name.strip()
#         print(f"Автопарк «{self.fleet_name}» открыт!")

#     # ────────────────────── МЕТОД ЭКЗЕМПЛЯРА ──────────────────────
#     def add_car(self, brand: str, model: str, vin: str):
#         """Добавляет машину после проверки VIN"""
#         vin = vin.strip().upper()
        
#         if not CarFleet.is_valid_vin(vin):
#             print("Ошибка: VIN не прошёл проверку!")
#             return False
            
#         if any(car['vin'] == vin for car in self.__cars):
#             print(f"Машина с VIN {vin} уже в парке!")
#             return False
            
#         car = {
#             'brand': brand.strip().title(),
#             'model': model.strip().title(),
#             'vin': vin,
#             'status': 'в парке'
#         }
#         self.__cars.append(car)
#         print(f"Добавлена: {brand} {model} ({vin})")
#         return True

#     # ────────────────────── КЛАСС-МЕТОД ──────────────────────
#     @classmethod
#     def total_cars(cls):
#         """Показывает общее количество машин во ВСЕХ автопарках"""
#         count = len(cls.__cars)
#         print(f"Всего машин в системе: {count}")
#         return count

#     # ────────────────────── СТАТИЧЕСКИЙ МЕТОД ──────────────────────
#     @staticmethod
#     def is_valid_vin(vin: str) -> bool:
#         """Проверка VIN: 17 символов, только буквы и цифры"""
#         if len(vin) != 17:
#             return False
#         return vin.replace('I', '').replace('O', '').replace('Q', '').isalnum()

#     # ────────────────────── КРАСИВЫЙ ВЫВОД ──────────────────────
#     def show_all_cars(self):
#         if not self.__cars:
#             print("Автопарк пуст!")
#             return
            
#         print(f"\n{'='*60}")
#         print(f"АВТОПАРК «{self.fleet_name}»".center(60))
#         print(f"{'='*60}")
#         for i, car in enumerate(self.__cars, 1):
#             print(f"{i:2}. {car['brand']} {car['model']}")
#             print(f"    VIN: {car['vin']} | Статус: {car['status']}")
#         print(f"{'='*60}\n")


# # ===================== ДЕМОНСТРАЦИЯ =====================
# if __name__ == "__main__":
#     park = CarFleet("Kyrgyz Auto 2025")
    
#     # Добавляем машины
#     park.add_car("Toyota", "Camry", "JTDBF4K75A1234567")
#     park.add_car("Mercedes", "S-Class", "W1K6G7GB8MA123456")
#     park.add_car("BMW", "X5", "5UXZV4C54D0B12345")
#     park.add_car("Lada", "Vesta", "XTA12345678901234")   # короткий VIN → ОТКАЗ
    
#     # Показываем
#     park.show_all_cars()
    
#     # Класс-метод
#     CarFleet.total_cars()
    
#     # Попробуем дубликат
#     park.add_car("Kia", "Rio", "JTDBF4K75A1234567")


#Task 4
from datetime import datetime
from abc import ABC, abstractmethod
from typing import List, Dict


# 1. БАЗОВЫЙ КЛАСС ПОЛЬЗОВАТЕЛЬ
class User:
    def __init__(self, username: str, email: str):
        self.username = username.strip()
        self.email = email.strip().lower()
        self.__posts: List['Post'] = []      # Приватный список постов
        self.__followers: List['User'] = []  # Приватные подписчики
    
    def follow(self, user: 'User'):
        if user != self and user not in self.__followers:
            self.__followers.append(user)
            print(f"@{self.username} → подписался на @{user.username}")
    
    def publish(self, post: 'Post'):
        post.author = self
        self.__posts.append(post)
        print(f"Новый пост от @{self.username}: {post.title}")
    
    def show_feed(self):
        print(f"\nЛЕНТА @{self.username}")
        print("="*50)
        for follower in self.__followers:
            for post in follower.__posts[-2:]:  # последние 2 поста
                print(f"@{follower.username}: {post.title} | {post.created_at}")
        print("="*50)


# 2. НАСЛЕДОВАНИЕ: Автор и Подписчик
class Author(User):
    def __init__(self, username: str, email: str, bio: str = ""):
        super().__init__(username, email)
        self.bio = bio.strip()


class Subscriber(User):
    def __init__(self, username: str, email: str):
        super().__init__(username, email)


# 3. АБСТРАКТНЫЙ ПОСТ
class Post(ABC):
    @staticmethod
    def validate_content(text: str) -> bool:
        """Статический метод: длина поста 1–5000 символов"""
        return 1 <= len(text.strip()) <= 5000
    
    @staticmethod
    def validate_date(date_str: str) -> bool:
        """Проверка корректности даты публикации"""
        try:
            datetime.strptime(date_str, "%Y-%m-%d")
            return True
        except:
            return False
    
    def __init__(self, title: str, content: str):
        if not self.validate_content(content):
            raise ValueError("Пост слишком короткий или длинный!")
        self.title = title.strip()
        self.content = content.strip()
        self.author = None
        self.created_at = datetime.now().strftime("%Y-%m-%d %H:%M")
    
    @abstractmethod
    def display(self):
        pass


# 4. ПОЛИМОРФИЗМ: разные типы постов
class TextPost(Post):
    def display(self):
        return f"Текст: {self.content[:100]}..." 

class ImagePost(Post):
    def __init__(self, title: str, image_url: str):
        super().__init__(title, "Изображение")
        self.image_url = image_url
    
    def display(self):
        return f"Фото: {self.image_url}"


# 5. ГЛАВНЫЙ КЛАСС — ПЛАТФОРМА
class BlogPlatform:
    __users: Dict[str, User] = {}   # Приватный реестр
    __posts: List[Post] = []        # Приватный архив
    
    @classmethod
    def register(cls, user: User):
        if user.username in cls.__users:
            print(f"@{user.username} уже зарегистрирован!")
            return False
        cls.__users[user.username] = user
        print(f"Зарегистрирован: @{user.username}")
        return True
    
    @classmethod
    def total_posts(cls) -> int:
        return len(cls.__posts)
    
    @classmethod
    def show_stats(cls):
        print(f"\nСТАТИСТИКА ПЛАТФОРМЫ")
        print(f"Пользователей: {len(cls.__users)}")
        print(f"Постов всего: {cls.total_posts()}")
        print(f"Авторов: {sum(1 for u in cls.__users.values() if isinstance(u, Author))}")


# ===================== ДЕМОНСТРАЦИЯ =====================
if __name__ == "__main__":
    # Создаём пользователей
    author1 = Author("dev_guru", "guru@mail.ru", "Пишу код и посты 🔥")
    author2 = Author("ai_master", "ai@future.kg", "ИИ — наше всё")
    sub1 = Subscriber("student_kg", "stud@edu.kg")
    
    # Регистрация
    BlogPlatform.register(author1)
    BlogPlatform.register(author2)
    BlogPlatform.register(sub1)
    
    # Публикации
    author1.publish(TextPost("Привет, Кыргызстан!", "Сегодня запускаю блог про Python! " * 20))
    author1.publish(ImagePost("Мой код", "https://i.imgur.com/code.jpg"))
    author2.publish(TextPost("Grok 4 вышел!", "xAI выпустили новую модель!"))
    
    # Подписки
    sub1.follow(author1)
    sub1.follow(author2)
    
    # Лента
    sub1.show_feed()
    
    # Статистика
    BlogPlatform.show_stats()
    
    # Проверка валидации
    try:
        bad_post = TextPost("Ошибка", "")
    except ValueError as e:
        print(f"Валидация сработала: {e}")