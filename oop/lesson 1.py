from unicodedata import digit




#  объектно ориентированное программирование # # # # # #
#



# class Products:
#      name_product="milk"
#      price_product=50
#      ob=1
#      color = 'red'
#
#      def show_price(self):
#         return ' цена молока стоит 50'
#
#      def show_ob(self):
#         return "просмотр объем молока 1 литр"
#
# product = Products()
# print(product.show_ob())
# print(product.show_price())


#
#
# class Person:
#      name='elida'
#      age=20
#      def show_name(self):
#          return self.name
#
# person = Person()
# print(person.show_name())


# #
# class User:
#     name='Elida'
#     email='elidaabdylieva1@gmail.com'
#     age=19
#     def show_name(self):
#         return 'ваша имя Elida'
#
# user=User()
# print(user.show_name())



#
# class Dog:
#     def __init__(self, name, age):
#         self.name = name
#         self.age = age
#
#     def bark(self):
#         return 'Гав'
#
# dog1=Dog('Шарик',4)
# print(dog1.bark())








#
#

# class Car:                                     # создание класса
# создание метода
#      def __init__(self, make, model, year):    #   __init__  это конструктор
#          self.make = make                      #  self ссылка на текущий экземпляр
#          self.model = model
#          self.year = year
#
#      def get_description(self):
#         return f"year:{self.year} make:{self.make} model:{self.model}"
#
# my_car = Car("Toyota", "Corolla", 2020)    # # Создание объекта
# my_car1=Car("Audi", "Mustang", 2000)
# my_car2=Car('Mercedes' Verde', 'Sony', 2000)
# print(my_car.get_description())
# print(my_car1.get_description())
# print(my_car2.get_description())




# class Cat:
#     name=None
#     age=None
#
#
#     def set_data(self,name,age):
#         self.name=name
#         self.age=age
#
#     def get_data(self):
#         return ( 'age:', self.age, 'name:', self.name)
#
# cat1=Cat()
# cat1.set_data('cat1',20)
# cat2=Cat()
# cat2.set_data('cat2',20)
# cat1.get_data()



#
#
# class Cat:
#     def __init__(self,name,age):
#         self.name=name
#         self.age=age
#
#     def set_data(self,name,age):
#         self.name=name
#         self.age=age
#     def get_data(self):
#         return self.name,self.age
#
# cat1=Cat("муся",36)
# cat2=Cat("рыся",4)
# print(cat1.get_data())
# print(cat2.get_data())




#
#
# class Dog:
#     name=('шарик')
#     age=18
#     def _init__(self,name,age):
#         self.name = name
#         self.age = age
#     def speak(self):
#         return (f'name: {self.name}\nage:{(self.age)}')
# dog=Dog()
# print(dog.speak())

#
#
# class Person:
#     def __init__(self,name,age):
#         self.name=name
#         self.age=age
#     def info(self):
#         return f"Меня зовут {self.name} мне {self.age} лет."
#
# person1=Person("Элида",19)
# print(person1.info())
#
# class Animal:
#     def sound(self):
#         return 'какой-то звук'
# class Dog(Animal):
#     def sound(self):
#         return 'ГАВ! ПРИВЕТ МУСЯ'
# class Cat(Animal):
#     def sound(self):
#         return "МЯУ! ПРИВЕТ ШУРИК"
#
# cat=Cat()
# dog=Dog()
# print(cat.sound())
# print(dog.sound())


#
# class Food:
#     def eat(self):
#         pass
# class apple(Food):
#     def eat(self):
#         return 'я люблю есть яблоко'
# class milk(Food):
#     def eat(self):
#         return 'я пью молоко'
# class bread(Food):
#     def eat(self):
#         return 'I eat bread'
#
# Food=[apple(),milk(),bread()]
# for food in Food:
#     print(food.eat())

#
# class Grade:
#     def __init__(self, grade):
#         self.grade = grade
#     def __eq__(self, other):
#         return self.grade == other.grade
#     def __gt__(self, other):
#         return self.grade > other.grade
#     def __lt__(self, other):
#         return self.grade < other.grade
# g1 = Grade(8)
# g2 = Grade(2)
# print(g1 == g2)
# print(g1 > g2)
# print(g1 < g2)



#
# class Cars:
#     model = 'BMW'
#     color = 'black'
#     year = 2020
#     def infocar(self):
#          return f'car information:\n{self.model}, {self.color}, {self.year}'
#     def carmove(self):
#         return f'car start moving {self.model}'
#
# cars = Cars()
# print(cars.infocar())
# print(cars.carmove())






#
# class Student:
#     def __init__(self,name):
#         self.name=name
#     def info(self):
#         return f'{self.name} учится в кафедре АУ'
#     def info2(self):
#         return f'{self.name} учится в кафедре ИИТ'
#
# student1=Student('Elida')
# student2=Student('Alina')
# print(student1.info())
# print(student2.info2())


#
# class Cars:
#     def __init__(self,  model,color, year):
#         self.model = model
#         self.color = color
#         self.year = year
#     def infocar(self):
#          return f'car information:\n{self.model}, {self.color}, {self.year}'
#     def carmove(self):
#         return f'car start moving {self.model}'
#
# cars = Cars('BMW', 'red', 1999)
# print(cars.infocar())


#
# class Person:
#     def __init__(self, name,surname,age,sport,address,food,studies):
#         self.name=name
#         self.surname=surname
#         self.age=age
#         self.studies=studies
#         self.address=address
#         self.food=food
#         self.sport=sport
#     def info_person(self):
#         return (f'{self.surname} {self.name}\nЖивет {self.address}\nЛет {self.age}\nУчится на втором курсе в {self.studies}')
#     def info_person2(self):
#         return f'Любить играть в {self.sport}\nЛюбимое блюдо {self.food}'
#
# person=Person('Elida','Abdykalieva',19,'волейбол','Bishkekе','манты','КГТУ')
# print(person.info_person())
# print(person.info_person2())




#
# class Food:
#     def __init__(self, name, price):
#         self.name = name
#         self.price = price
#
#     def price_food(self):
#         return f'1 кг {self.name}  стоит {self.price}  сом'
#
# food1=Food("картошка",45)
# food2=Food('перец',100)
# food3=Food('яблоко ',60)
# print(food1.price_food())


#
# class Soda:
#     def __init__(self, ingredient=None):
#         if isinstance(ingredient, str):
#             self.ingredient = ingredient
#         else:
#             self.ingredient = None
#
#     def show_my_drink(self):
#         if self.ingredient:
#             print(f'Газировка и {self.ingredient}')
#         else:
#             print('Обычная газировка')
#
# drink1 = Soda()
# drink2 = Soda('малина')
# drink3 = Soda(5)
# drink1.show_my_drink()
# drink2.show_my_drink()
# drink3.show_my_drink()

#
# class TriangleChecker:
#     def __init__(self, sides):
#         self.sides = sides
#
#     def is_triangle(self):
#         if all(isinstance(side, (int, float)) for side in self.sides):
#             if all(side > 0 for side in self.sides):
#                 sorted_sides = sorted(self.sides)
#                 if sorted_sides[0] + sorted_sides[1] > sorted_sides[2]:
#                     return 'Ура, можно построить треугольник!'
#                 return 'Жаль, но из этого треугольник не сделать'
#             return 'С отрицательными числами ничего не выйдет!'
#         return 'Нужно вводить только числа!'
#
#
# # Тесты
# triangle1 = TriangleChecker([2, 3, 4])
# print(triangle1.is_triangle())
# triangle2 = TriangleChecker([77, 3, 4])
# print(triangle2.is_triangle())
# triangle3 = TriangleChecker([77, 3, 'Сторона3'])
# print(triangle3.is_triangle())
# triangle4 = TriangleChecker([77, -3, 4])
# print(triangle4.is_triangle())



#
# class Product:
#     def __init__(self, name, price, quantity):
#         self.name = name
#         self.price = price
#         self.quantity = quantity
#
#
#     def product_info(self):
#         return f"{self.name}: ${self.price}, in stock: {self.quantity}"
#
#
# product1=Product('milk', 100, 2)
# print(product1.product_info())


# class User:
#     def __init__(self,name,age,email,is_active):
#         self.name = name
#         self.age = age
#         self.email = email
#         self.is_active = is_active
#
#     def info(self):
#         return f'Name:{self.name}\nAge: {self.age}\nemail:{self.email}\nis_active:{self.is_active}'
#     def status(self):
#         self.is_active=not self.is_active
#         return f'Изменение активности {  self.is_active}'
#
# user=User('Elida',19,'Abdykalieva1@gmail.com',True)
# print(user.info())
# print(user.status())
# print(user.info())


















#
# class Cars:
#     def __init__(self,  model,color, year):
#         self.model = model
#         self.color = color
#         self.year = year
#     def info(self):
#         return f'Информация о машине:\nМодель:{self.model}\nЦвет:{self.color}\nГОД:{self.year}'
#     def carmove(self):
#         return f'{self.model}  начала двигаться'
#
# car1 = Cars('BMW', 'красный', 1999)
# car2=Cars('Mercedes', 'blue', 2005)
# car3=Cars('KIA', 'black', 2012)
#
# print(car1.info())
# # print(car2.info())
# # print(car3.info())
# print(car1.carmove())

#
# class Food:
#     def __init__(self, name, price):
#         self.name = name
#         self.price = price
#
#     def price_food(self):
#         return f'1 кг {self.name}  стоит {self.price}  сом'
#
# food1=Food("картошка",45)
# food2=Food('перец',100)
# food3=Food('яблоко ',60)
# print(food1.price_food())
# print(food2.price_food())
# print(food3.price_food())
#


#
# class Book:
#     def __init__(self, genre,page,price,name_book,author):
#         self.genre = genre
#         self.page = page
#         self.price = price
#         self.author = author
#         self.name_book = name_book
#     def info(self):
#         return (f"Информация о книге:\nНазвание книги:{self.name_book}\nАвтор:{self.author}\n"
#                 f"Жанр:{self.genre}\nСтраница:{self.page}\nЦена:{self.price}")
#     def sell_book(self):
#         return f'Книга по названию:{self.name_book} есть на продаже'
#
# book1=Book('Ужас',500,250,"Сияние","Стивен Кинг")
# book2=Book('Роман',700,300,"Ала качуу","Айсулуу")
# print(book1.info())
# print(book1.sell_book())
# # print(book2.info())
# # print(book1.name_book)
# # print(book1.price)
#

#
# class Student:
#     def __init__(self,name,group):
#         self.name=name
#         self.group=group
#     def study(self):
#         return f'Студент по имение {self.name} учится в группе {self.group}'
#
# s1=Student('Элида',"УТС-1-24")
# s2=Student("Алина","ПИИ-1-24")
# print(s1.study())
# print(s2.study())



#
# class Plane:
#     def __init__(self,model,year,speed,is_flaying):
#         self.model = model
#         self.year = year
#         self.speed = speed
#         self.is_flaying=is_flaying
#     def take_off(self):
#         if not self.is_flaying:
#             return f'самолет {self.model} взлетел'
#         else:
#             return f'самолет уже в воздухе '
#     def land(self):
#          if not self.is_flaying:
#              return f'самолет {self.model} делает посадку'
#          else:
#              return f"самолет {self.model}уже на земле"
#
#     def info(self):
#         return f'Model:{self.model}\nyear{self.year}\nspeed:{self.speed}'
#
# plane1=Plane(" ТУ-150 ",2000,8500,True)
# plane2=Plane("АН-20",2000,7500,False)
# print(plane2.take_off())
# print(plane1.land())
#




#
#
# class BankAccount:
#     def __init__(self, balance):
#         self.balance = balance
#     def deposit(self, amount):
#         self.balance += amount
#     def withdraw(self, amount):
#         if amount<=self.balance:
#             amount -= self.balance
#         else:
#             print('Недостаточно средств')
#     def show(self):
#         print( 'Баланс', self.balance)
#
# a1=BankAccount(1000)
# a1.deposit(500)
# a1.withdraw(100)
# a1.show()
#



#
# class Person:
#     def __init__(self, name, age):
#         self.name = name
#         self.age = age
# class Teacher(Person):
#     def __init__(self, name, age,subject):
#         super().__init__(name, age)
#         self.subject = subject
#     def info(self):
#         return f'{self.name} {self.age} лет,предмет:{self.subject}'
# teacher=Teacher('Alina',19,"Math")
# print(teacher.info())


#
# class Car:
#     def __init__(self):
#         self._speed=0
#     def set_speed(self,speed):
#         if speed >= 0:
#             self.__speed=speed
#     def get_speed(self):
#         return self.__speed
# car=Car()
# car.set_speed(100)
# print(car.get_speed())








#
# class Rectangle:
#     def __init__(self, width, height):
#         self.width = width
#         self.height = height
#     def area(self):
#         return self.width * self.height
#     def perimeter(self):
#         return 2 * (self.width + self.height)
#
# r1=Rectangle(10,20)
# r2=Rectangle(120,20)
# print(r1.area())
# print(r1.perimeter())


#
# class Person:
#     def __init__(self, name, age):
#         self.name = name
#         self.age = age
# class Employee(Person):
#     def __init__(self, name, age, salary):
#         super().__init__(name, age)
#         self.salary = salary
#     def info(self):
#         return f'{self.name} получает зарплату не меньше {self.salary} тыч'
# e1=Employee('Алина',22,60)
# e2=Employee('Aidana',28,70)
# print(e1.info())

#
# class OnlineCourse:
#     def __init__(self, course_name):
#         self.course_name = course_name
#         self.students = []
#     def add_student(self, student):
#         self.students.append(student)
#     def remove_student(self, student):
#         if student in self.students:
#             self.students.remove(student)
#             print(f'{student} удален из курса')
#         else:
#             print ('Студент не найден')
#     def show_students(self):
#         print(f'Студенты из курса {self.course_name}:')
#         for student in self.students:
#             print(student)
# c=OnlineCourse("ОРТ")
# c.add_student('Alina')
# c.add_student('Aidana')
# c.add_student('Anna')
# c.add_student('ELida')
# c.show_students()
# c.remove_student('Alina')
# c.show_students()

#
# class Person:
#     def __init__(self, name, age):
#         self.name = name
#         self.age = age
#     def info(self):
#         return f'{self.name}, {self.age} лет.'
# class Student(Person):
#     def __init__(self, name, age):
#         super().__init__(name, age)
#         self.__grades=[]
#     def add_grade(self, grades):
#         if 0<=grades<=100:
#             self.__grades.append(grades)
#     def average_grade(self):
#         if len(self.__grades)==0:
#             return 0
#         return sum(self.__grades)/len(self.__grades)
#     def info(self):
#         return f'Студент:{self.name} средний балл:{self.average_grade():.1f}'
#
# class Teacher(Person):
#     def __init__(self, name, age, subject):
#         super().__init__(name, age)
#         self.subject=subject
#     def info(self):
#         return f'Препод:{self.name} предмет:{self.subject}'
# class Course:
#     def __init__(self, course_name,teacher):
#         self.course_name=course_name
#         self.teacher=teacher
#         self.students=[]
#     def add_student(self, student):
#         self.students.append(student)
#     def remove_student(self, student):
#         if student in self.students:
#             self.students.remove(student)
#     def show_students(self):
#         print(f'\nКурс: {self.course_name}')
#         print(self.teacher.info())
#         print('Студенты')
#         for student in self.students:
#             print(student.info())
#
# teacher=Teacher('Alina',18,'OOP')
# s1=Student('Alina',24)
# s2=Student('Aiperi',22)
#
# s1.add_grade(90)
# s1.add_grade(80)
#
# s2.add_grade(100)
# s2.add_grade(95)
#
# course=Course('Python для начинающих',teacher)
# course.add_student(s1)
# course.add_student(s2)
#
# course.show_students()



#
# class Book:
#     def __init__(self, title, author,year):
#         self.title = title
#         self.author = author
#         self.year = year
#         self.is_available = True
#
#
#     def info(self):
#         status='книга доступно' if self.is_available else 'недоступно'
#         return f'Название:{self.title}\nАвтор:\n{self.author} {self.year}-{status}'
#
#
#     def borrow(self):
#         if self.is_available:
#             self.is_available = False
#             print( f'книга {self.title} выдана')
#         else:
#             print (f"книга{self.title}  не доступно")
#
#
#     def return_book(self):
#         self.is_available = True
#         print( f'Книга {self.title} возвращена в библиотеку')
#
# class Person:
#     def __init__(self, name):
#         self.name = name
#     def info(self):
#         return f'Имя:{self.name}'
#
#
# class Reader(Person):
#     def __init__(self, name):
#         super().__init__(name)
#         self.borrowed_books = []
#
#
#
#     def take_book(self, book):
#         if book.is_available and book not in self.borrowed_books:
#             book.borrow()
#             self.borrowed_books.append(book)
#         else:
#             print('Нельзя взять эту книгу')
#
#
#     def return_book(self, book):
#         if book in self.borrowed_books:
#             book.return_book()
#             self.borrowed_books.remove(book)
#         else:
#             print( "Этой  книги нет  у читателя")
#
#     def show_books(self):
#         print( f'\nКниги у учителя {self.name}')
#         if not self.borrowed_books:
#             print('нет книги')
#         for book in self.borrowed_books:
#             print(book.title)
#
#
# class Library:
#     def __init__(self):
#         self.books = []
#
#
#     def add_book(self, book):
#         self.books.append(book)
#         print(f'Книга {book.title} добавлена в библиотеку ')
#
#
#
#     def remove_book(self, book):
#         if book in self.books:
#             self.books.remove(book)
#             print(f'Книга {book.title} удалена из библиотеки')
#         else:
#            print(f'Книги нет в библиотеке')
#
#     def show_available_books(self):
#         print(f'\nДоступные книги')
#         for book in self.books:
#             if book.is_available:
#                 print(book.info())
# library = Library()
#
# book1=Book('City',"Алина",2000)
# book2=Book('live',"Элида",2005)
# book3=Book('Richerd',"Айпери",2012)
# library.add_book(book1)
# library.add_book(book2)
# library.add_book(book3)
#
# reader=Reader('Elida')
#
# library.show_available_books()
# reader.take_book(book1)
# reader.take_book(book2)
#
# reader.show_books()
# library.show_available_books()
#
# reader.return_book(book1)
#
# reader.show_books()
# library.show_available_books()








# class Person:
#     def __init__(self, name, age):
#         self.name = name
#         self.age = age
#     def info(self):
#         return f'{self.name} is {self.age} years old'
#
#     def __str__(self):
#         return f'{self.name} is {self.age} years old'
#
#
# class Student(Person):
#     def __init__(self, name, age, student_id,):
#         super().__init__(name, age)
#         self.student_id = student_id
#         self.__grades = []
#
#     def add_grade(self, grade):
#         if 0 <= grade <= 100:
#             self.__grades.append(grade)
#         else:
#             print('Оценка должна быть от 0 до 100')
#
#     def avarage_grades(self):
#         if not self.__grades:
#             return 0
#         return sum(self.__grades) / len(self.__grades)
#
#     def info(self):
#         return (
#             f'Студент: {self.name}\n'
#             f'ID: {self.student_id}\n'
#             f"Средний балл:{self.avarage_grades():.2f}"
#         )
#
#     def __str__(self):
#         return self.info()
#
#
# class Professor(Person):
#     def __init__(self, name, age, department):
#         super().__init__(name, age)
#         self.department = department
#         self.courses = []
#
#     def add_course(self, course):
#         if course not in self.courses:
#             self.courses.append(course)
#
#     def info(self):
#         courses_names=[course.course_name for course in self.courses]
#         courses_str=', '.join(courses_names) if courses_names else 'нет курсов'
#         return (
#             f'Преподаватель: {self.name}\n'
#             f'Кафедра: {self.department}\n'
#             f'Курс: {courses_str}'
#         )
#     def __str__(self):
#         return self.info()
#
# class Course:
#     def __init__(self,course_name,professor):
#         self.course_name = course_name
#         self.professor = professor
#         self.students = []
#     def add_student(self, student):
#         if student not in self.students:
#             self.students.append(student)
#         else:
#             print('Студент уже записан на курс')
#     def remove_student(self, student):
#         if student in self.students:
#             self.students.remove(student)
#         else:
#             print('Студент не найден')
#
#     def show_students(self):
#         print(f'\nСтуденты курса:{self.course_name}')
#         if not self.students:
#             print('НЕт студентов')
#         for student in self.students:
#             print(student.name)
#     def __str__(self):
#         return (
#             f'Курсы: {self.course_name}\n'
#             f'Преподаватель: {self.professor.name}\n'
#             f"Количество студентов:{len(self.students)}"
#         )
# class University:
#     def __init__(self,name):
#         self.name = name
#         self.students = []
#         self.courses = []
#         self.professors = []
#     def add_student(self, student):
#         if student not in self.courses:
#             self.courses.append(student)
#         else:
#             print('Такой студент уже существует')
#
#     def add_course(self, course):
#         if course not in self.courses:
#             self.courses.append(course)
#         else:
#             print('Такой курс уже существует')
#
#     def add_professor(self, professor):
#         if professor not in self.professors:
#             self.professors.append(professor)
#         else:
#             print('Такой преподаватель уже существует')
#
#     def enroll_student(self, student,course):
#         if student not in self.students and course in self.courses:
#             course.add_student(student)
#
#         else:
#             print('Студент или курс не найден в уник')
#
#
#     def show_all_students(self):
#         print('Курсы университета',{self.name})
#         if not self.courses:
#             print('no cour')
#         for course in self.courses:
#             print(course)
#
#     def __str__(self):
#         return (
#             f'Университет: {self.name}\n'
#             f'Преподаватель:{len(self.professors)}\n'
#             f'Студентов:{len(self.students)}\n'
#             f'К:{len(self.courses)}'
#         )
#
# uni=University('KGTY')
#
#
#
# prof=Professor('Aibek',45,'Matem')
# uni.add_student(prof)
#
# s1=Student('Alina',18,'SST1')
# s2=Student('Aidana',19,'FFT2')
#
# uni.add_student(s1)
# uni.add_student(s2)
#
#
# cour=Course("Python",prof)
# uni.add_course(cour)
#
#
#
# uni.enroll_student(s1,cour)
# uni.enroll_student(s2,cour)
#
# s1.add_grade(90)
# s1.add_grade(85)
#
# s2.add_grade(70)
# s2.add_grade(60)
#
# print(uni)
#
#
# uni.show_all_students()
#
# uni.show_all_students()





























#
#
# class Employee:
#     def __init__(self, name,position, salary,experience,department,city):
#         self.name = name
#         self.position = position
#         self.salary = salary
#         self.experience = experience
#         self.department = department
#         self.city = city
#
#
#
#
# e1=Employee('Elida',"Системный администратор",50000,6,"IT-отдел","Каракол")
# e2=Employee('Alina','Менеджер',30000,5,"Отдел продаж","Бишкек")
# e3=Employee('Meder',"Бухгалтер",40000,7,"Финансовом отделе","Балыкчы")
#
# print(e1.name,e1.position)











# Принципы ООП

#Инкапсуляция-ограничение доступа к составляющим объект компонентам
# Наследование-создания новых классов (потомков/производных) на основе существующих (родительских/базовых
# Полиморфизм-много форм, позволяющая объектам разных классов реагировать на один и тот же метод (команду) по-своему



# getter and setter

# getter закрытый поля коргозуу
# setter жабык поля озгортуу киргизуу
#
#
#
# class Person:
#     def __init__(self, name, age):
#         self.name = name
#         self.__age = age
#
#     def get_age(self):
#         return f'Текущий возраст:{self.__age}'
#
#
#
#     def set_age(self,new_age):
#         if new_age > 0:
#             self.__age = new_age
#             return f'Ваш возраст успешно обновлен:{self.__age}'
#         else:
#             print( 'Ваш возраст не правильно введен')
#
#
#
# person = Person("Elida", 18)
# print(person.get_age())
# print(person.set_age(0))
# print(person.get_age())


#
# class Person:
#     def __init__(self, name, age):
#         self.__name = name
#         self.age = age
#
#     def get_name(self):
#         return f'Ваше имя {self.__name}'
#
#     def set_name(self, new_name):
#         if len(new_name) >= 5:
#             self.__name = new_name
#             return f'Ваша имя обновлена на имя  {self.__name}'
#         else:
#             print('Ваша имя не правильное')
#
#
# person=Person('Alina',19)
# print(person.get_name())
#
# print(person.set_name('Elid'))
# print(person.get_name())
#
# #
#
# class BankAccount:
#     def __init__(self,balance):
#         self.__balance=balance
#
#     def info(self):
#         return f'Ваш текущий баланс {self.__balance} сом'
#
#
#
#     def deposit(self, amount):
#         if amount > 0:
#             self.__balance+=amount
#             return f"Счёт пополнен."
#         else:
#             return 'Ошибка'
#
#
#
#     def take_off(self,amount):
#         if amount > self.__balance:
#             return f'Не достаточна средств для снятие.'
#         else:
#             self.__balance-=amount
#             return f'Снятие денег на сумму {amount}'
#
#
#
#
# b=BankAccount(1000)
# print(b.info())
#
# print(b.deposit(-200))
# print(b.info())
#
# print(b.deposit(600))
# print(b.info())
#
#
#
# print(b.take_off(2500))
# print(b.info())
#
#
#
# print(b.take_off(250))
# print(b.info())
#
#
# print(b.deposit(500))
# print(b.deposit(450))
# print(b.deposit(360))
# print(b.deposit(700))
# print(b.info())
# print(b.take_off(2560))
# print(b.info())
#
# print(b.take_off(850))
# print(b.info())
#
# #
#

#
#
# class SmartDevice:
#     def __init__(self, brand, model,battery_level,is_on):
#         self.brand = brand
#         self.model = model
#
#
#         if battery_level<0:
#             self.__battery_level = 0
#         elif battery_level>100:
#             self.__battery_level = 100
#         else:
#             self.__battery_level = battery_level
#
#         self.is_on = True
#
#     def turn_on(self):
#         if self.__battery_level==0:
#             return ' заряд должен быть больше нуля'
#         self.is_on = True
#         return 'Устройства включена'
#
#     def turn_off(self):
#         self.is_on = False
#         return "Устройства выключена"
#
#     def charge(self,amount):
#         if amount <= 0:
#             return 'Должен быть положительным'
#
#         self.__battery_level += amount
#         if self.__battery_level>100:
#             self.__battery_level = 100
#
#             return f'Заряд увиличен. Текущий заряд {self.__battery_level}'
#
#
#     def use(self,minutes):
#         if  not self.is_on:
#             return 'Ошибка'
#
#         if minutes <=0:
#             return 'минута должен быть положительным'
#
#         if self.__battery_level<minutes:
#             self.__battery_level =0
#             self.is_on =False
#             return ' Не достаточна заряда.Устройства выключена'
#
#
#         self.__battery_level += minutes
#         return f"использовалась {minutes}"
#
#     def get_status(self):
#         status= 'да'
#         return f'Устройства:{self.brand} {self.model} | Включена:{status} | Заряд: {self.__battery_level} %'
#
#
#
# device = SmartDevice("Samsung", "Galaxy", 45, True)
#
# print(device.turn_on())
# print(device.use(0))
# print(device.charge(20))
# print(device.get_status())






# class Car:
#     def __init__(self):
#         self.speed = 0
#
#     def set_speed(self, speed):
#         if speed >= 0:
#             self.speed = speed
#         else:
#             print("Скорость не может быть отрицательной")
#
#     def add_of(self, other):
#         if other>0:
#             self.speed += other
#             return f'Добавлен  {other} км/ч скорость '
#         else:
#             return 'Ошибка'
#
#
#
#     def get_speed(self):
#         return f'Tекущая скорость машины {self.speed} км/ч'
#
#
#
# car = Car()
# print( car.get_speed())
#
#
# car.set_speed(60)
# print( car.get_speed())
#
#
# print(car.add_of(40))
# print( car.get_speed())
#


# oop объектно ориентированное программирование # #


# Наследование
# родительский класс - передает
# и дочерний класс - наследует

#
# class Animal:
#     def __init__(self, age , color,  type):
#         self.age = age
#         self.color = color
#         self.type = type
#
#
#     def move(self):
#         return "двигаться в вперед 10 шагов"
#
#     def sleep(self):
#         return " идти спать"
#
# class Dog(Animal):
#     def __init__(self, age, color,  type, name, paroda, vioce):
#         self.age = age
#         self.color = color
#         self.type = type
#         self.name = name
#         self.paroda = paroda
#         self.voice = vioce
#
#
#
#     def vioce(self):
#         return f"{self.name}\nголос-{self.voice}"
#
#
# class Kangaroo(Animal):
#     def __init__(self, age, color,  type,weight,tailLength):
#         super().__init__(age,color,type)
#         self.weight = weight
#         self.tailLength = tailLength
#
#
#     def info(self):
#         return f'Самые крупные кенгуру могут весит до {self.weight} кг'
#
#     def jump(self):
#         return 'Кенгуру не умеет ходить назад'
#
#
#
# #
# # dog = Dog(5,"black","DOG","Rex", "avcharka","Гав")
# # print(dog.vioce())
#
#
# k=Kangaroo(5,"orange","KANGAROO", 90,120)
# print(k.info())
# print(k.jump())
# #
# #
# # class Person:
# #     def __init__(self, name, age):
#         self.name = name
#         self.age = age
#
#
# class Teacher(Person):
#     def __init__(self, name, age,subject):
#         super().__init__(name, age)
#         self.subject = subject
#     def info(self):
#         return f'Преподаватель-{self.name}\nЛет:{self.age}\nпредмет:{self.subject}'
#
# class Student(Person):
#     def __init__(self, name, age,group,university):
#         super().__init__(name, age)
#         self.group = group
#         self.university = university
#
#     def info(self):
#         return f'{self.name} учится в группе {self.group} в {self.university}'
#
#
#
#
# teacher=Teacher('Alina',19,"Mатематика")
# print(teacher.info())
#
# student=Student('Elida',19,'УТС-1-24','КГТУ')
# print(student.info())



#
#
# class User:
#     def __init__(self, username, password, role):
#         self.username = username
#         self.__password = password
#         self.__role = role
#
#
#
#     def get_role(self):
#         return f'Роль пользователя {self.__role}'
#
#
#     def check_password(self, password):
#         if password != self.__password:
#             return 'Пароль не верный'
#         else:
#             return "Пароль верный"
#
#
#     def change_password(self, old_password, new_password):
#
#         if old_password == self.__password:
#             new_password=self.__password
#             return f'Пароль изменен na {new_password}'
#         else:
#            return "Старый пароль не верный"
#
#
# class Admin(User):
#     def __init__(self, username, password):
#         self.username = username
#         self.password = password
#         self.role = "admin"
#
#     def delete_user(self, user):
#        return f'Администратор удалил пользователя {user}.'
#
#
# user=User('Alina','abd2007','администратор')
# admin = Admin('Elida','abd2007')
#
# # print(user.__role)
# print(user.get_role())
#
#
# print(user.check_password('852863'))
# print(user.check_password('abd2007'))
# print(user.change_password("85241","741"))
# print(user.change_password('abd2007','elida07'))
#
# print(admin.delete_user('Alina'))


#
# class Monitor:
#     def __init__(self):
#         pass
#
#     def on(self):
#         return "Монитор включен"
#
# class Keyboard:
#     def __init__(self):
#         pass
#
#     def type(self):
#          return "клавиатура печатает"
# class Mouse:
#     def __init__(self):
#         pass
#
#     def click(self):
#         return "мышь кликает"
#
# class Computer:
#     def __init__(self,brand):
#         self.brand=brand
#         self.Monitor=Monitor()
#         self.Keyboard=Keyboard()
#         self.Mouse=Mouse()
#
#     def start(self):
#         return f'{self.brand}:компьютер включен'
# #
# pc=Computer('Lenovo')
# print(pc.start())
# print(pc.Monitor.on())
# print(pc.Keyboard.type())
# print(pc.Mouse.click())





#






#
#
# class Users:
#     def __init__(self, name, surname, age, gender):
#         self.name = name
#         self.surname = surname
#         self.age = age
#         self.gender = gender
#
#
#     def info_user(self):
#         return "full information user"
#
#
#
# class User(Users):
#     def __init__(self, name, surname, age, gender):
#         self.name = name
#         self.surname = surname
#         self.age = age
#         self.gender = gender
#
#     def info_user(self):
#         return "information the user"
#
#
#
#
#     def info_user(self,new_age):
#         if new_age > 18:
#             self.age = new_age
#             return f'Вы совершеннолетний.Ваш возраст {new_age}'
#         else:
#             return f'Вы не совершеннолетний.Ваш возраст {new_age}'
#
#     # def name_user(self,new_name):
#     #     if len(new_name) >= 5:
#     #         self.name = new_name
#     #     else:
#     #         return 'не возможно изменить'
#     #
#
#
#
#
# users = Users("Arsen", "Jusupov", 21, "man")
# user = User("Arsen", "Jusupov", 21,"man")
#
# print(users.info_user())
#
# print(user.info_user(18)
#
#
# )


#
# from math import pi

#
# class Shape:
#     def __init__(self, name):
#         self.name = name
#
#     def area(self):
#         pass
#
#     def fact(self):
#         return "I am a two-dimensional shape."
#
#     def __str__(self):
#         return self.name
#
#
# class Square(Shape):
#     def __init__(self, length):
#         super().__init__("Square")
#         self.length = length
#
#     def area(self):
#         return self.length**2
#
#     def fact(self):
#         return "Squares have each angle equal to 90 degrees."
#
#
# class Circle(Shape):
#     def __init__(self, radius):
#         super().__init__("Circle")
#         self.radius = radius
#
#     def area(self):
#         return pi*self.radius**2
#
#
# a = Square(4)
# b = Circle(7)
# print(b)
# print(b.fact())
# print(a.fact())
# print(b.area())


#
# class T1:
#     def __init__(self, a, b):
#         self.a = a
#         self.b = b
#
#     def total(self):
#         return f'Sum: {self.a + self.b}'
#
#
# class T2:
#     def __init__(self, text):
#         self.words = text.split()
#
#     def total(self):
#         return len(self.words)
#
#
# t1 = T1(5, 6)
# t2 = T2('red blue yellow')
#
# print(t1.total())  # Sum: 11
# print(t2.total())  # 3




# # class Table:
# #     def __init__(self, l, w, h):
# #         self.length = l
# #         self.width = w
# #         self.height = h
# #     def square(self):
# #         return self.width * self.length
# #
# # class ComputerTable(Table):
# #     def square(self):
# #         return (self.width - 0.2) * (self.length - 0.1)
# #
# # tables = [ComputerTable(0.8, 0.6, 0.7),
# #           Table(1, 2, 1),
# #           Table(0.9, 0.6, 0.8),
# #           ComputerTable(2, 1, 0.75)]
# #
# # for i in tables:
#     print(i.square())




#
#
# class Employee:
#     def __init__(self, name, salary):
#         self.__name = name
#         self.__salary = salary
#
#
#     def get_salary(self):
#         return self.__salary
#
#     def set_salary(self,new_salary):
#         if new_salary>=0:
#             self.__salary=new_salary
#         # else:
#         #     return 'Зарплата не может быть меньше нуля'
#
#     def calculate_salary(self):
#         return f'Базовая зарплата {self.__salary}'
#
#
#
#
#
# class Manager(Employee):
#     def __init__(self,name,salary,bonus):
#         super().__init__(name,salary)
#         self.bonus = bonus
#
#     def calculate_salary(self):
#         return f'Зарплата менеджера {self.bonus+self.get_salary()} c бонусом {self.bonus}'
#
# class Developer(Employee):
#     def __init__(self,name,salary,payment,hour):
#         super().__init__(name, salary)
#         self.payment = payment
#         self.hour = hour
#
#     def calculate_salary(self):
#         if self.hour>0:
#             self.__salary=self.payment*self.hour
#             return f'Базовая зарплата Разработчика {self.__salary} за час с оплатой-{self.payment}'
#         else:
#             return 'Разработчик не работал'
#
#
#
#
# emp=Employee('Aiperi',100000)
# manager=Manager('Alina',30000,4000)
# developer=Developer('Aidana',50000,2500,3)
#
#
#
# print(emp.calculate_salary())
# print(manager.calculate_salary())
# print(developer.calculate_salary())









