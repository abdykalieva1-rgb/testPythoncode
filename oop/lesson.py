#
#
# class Person:
#     def __init__(self, name, age):
#         self.name = name
#         self.age = age
#
#     def info(self):
#         return f'name: {self.name}, age: {self.age}'
#     def __str__(self):
#         return f'name: {self.name} {self.age}'
#
#
# class Voter(Person):
#     def __init__(self,name,age,voter_id):
#         super().__init__(name,age)
#         self.voter_id = voter_id
#         self.__has_voted = False
#
#
#
#
#     def vote(self,candidate):
#         if not self.__has_voted:
#             candidate.receive_vote()
#             self.__has_voted = True
#         else:
#             print(f'{self.name} уже проголосовал')
#
#
#     def info(self):
#         status='проголосовал' if self.__has_voted else ' ne проголосовал'
#         return f'Name: {self.name} (Id:{self.voter_id} Status:{status})'
#
#
#     def __str__(self):
#         return f'Name: {self.name} (Id:{self.voter_id})'
#
#
# class Candidate:
#     def __init__(self, name, party):
#         self.name = name
#         self.party = party
#         self.__votes = 0
#
#     def receive_vote(self):
#         self.__votes += 1
#
#     def __str__(self):
#         return f'Candidate({self.name}, {self.party}, Голоса: {self.__votes})'
#
#     # Можно добавить __eq__ для сравнения кандидатов по имени и партии
#     def __eq__(self, other):
#         if isinstance(other, Candidate):
#             return self.name == other.name and self.party == other.party
#         return False
#
#
#
#
# class Admin(Person):
#     def __init__(self,name,age):
#         super().__init__(name,age)
#         self.__registered_voters = []  # приватный список зарегистрированных избирателей
#         self.__candidates = []
#
#     def add_candidate(self,candidate):
#         if candidate not in self.__candidates:
#             self.__candidates.append(candidate)
#             return f"Кандидат {candidate.name} добавлен"
#         else:
#             return'Кандидат уже есть выборе'
#
#     def register_voter(self,voter):
#         if voter not in self.__registered_voters:
#             self.__registered_voters.append(voter)
#             return 'Избиратель успешно зарегистрирован'
#         else:
#             return "Избиратель уже зарегистрирован"
#
#
#     def info(self):
#         return (f'Всего зарегистрировались {len(self.__registered_voters)}\n'
#                 f'Новые кандидаты {len(self.__candidates)}')
#
#     def show_voters(self):
#         return [voter.name for voter in self.__registered_voters]
#
#     def show_candidates(self):
#         return [candidate.name for candidate in self.__candidates]
#
#     def __str__(self):
#         return f"Admin({self.name})"
#
#
#
# class Election:
#     def __init__(self,election_name):
#         self.election_name = election_name
#         self.list_of_candidates = []
#         self.list_of_voters =[]
#
#     def add_candidate(self,candidate):
#         if candidate not in self.list_of_candidates:
#             self.list_of_candidates.append(candidate)
#             return f'Кандидат {candidate.name} добавлен'
#         else:
#             return "Кандидат уже есть"
#
#     def register_voter(self,voter):
#         if voter not in self.list_of_voters:
#             self.list_of_voters.append(voter)
#             return 'Избиратель зарегистрирован'
#         else:
#             return "Избиратель уже зарегистрирован"
#
#     def vote(self, voter, candidate):
#         if voter not in self.list_of_voters:
#             return f'Избиратель {voter.name} не зарегистрирован'
#         if candidate not in self.list_of_candidates:
#             return f'Кандидат {candidate.name} не зарегистрирован'
#         if getattr(voter, '_Voter__has_voted', False):  # проверка приватного поля
#             return f'{voter.name} уже проголосовал'
#         # Всё ок — голосуем
#         candidate.receive_vote()
#         voter._Voter__has_voted = True  # помечаем, что избиратель проголосовал
#         return f'{voter.name} проголосовал за {candidate.name}'
#
#     def show_voters(self):
#         return [voter.name for voter in self.list_of_voters]
#
#     # Показать всех кандидатов
#     def show_candidates(self):
#         return [candidate.name for candidate in self.list_of_candidates]
#
#     # Показать результаты выборов
#     def show_results(self):
#         results = {c.name: getattr(c, '_Candidate__votes', 0) for c in self.list_of_candidates}
#         return results
#
#
# # Создаём кандидатов
# c1 = Candidate("Пётр", "Партия A")
# c2 = Candidate("Ольга", "Партия B")
#
# # Создаём избирателей
# v1 = Voter("Иван", 25, 101)
# v2 = Voter("Анна", 22, 102)
# v3 = Voter("Сергей", 30, 103)
#
# # Создаём администратора
# admin1 = Admin("Мария", 40)
#
# # Администратор добавляет кандидатов и регистрирует избирателей
# print(admin1.add_candidate(c1))
# print(admin1.add_candidate(c2))
# print(admin1.register_voter(v1))
# print(admin1.register_voter(v2))
# print(admin1.register_voter(v3))
#
# print(admin1.info())
# # Admin Мария — Зарегистрировано избирателей: 3, Кандидатов: 2
#
# # Создаём выборы
# election = Election("Выборы 2026")
#
# # Добавляем кандидатов и избирателей в выборы
# election.add_candidate(c1)
# election.add_candidate(c2)
# election.register_voter(v1)
# election.register_voter(v2)
# election.register_voter(v3)
#
# # Избиратели голосуют
# print(election.vote(v1, c1))
# print(election.vote(v2, c2))
# print(election.vote(v3, c1))
#
# # Результаты
# print(election.show_results())
# # {'Пётр': 2, 'Ольга': 1}
