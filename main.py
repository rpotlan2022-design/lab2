# Основні типи даних
a = 10                
b = 3.14              
name = "Python"       
is_active = True      
values = [1, 2, 3]    
settings = {"mode": "dark", "volume": 70}  # dict

print(type(a), type(b), type(name), type(is_active), type(values), type(settings))

# Власний приклад (AI):
x, y = 7, 2
print(f"Сума: {x+y}, різниця: {x-y}, добуток: {x*y}, ділення: {x/y}")


# Умовні оператори
age = 17

if age >= 18:
    print("Доступ дозволено")
elif age >= 14:
    print("Доступ частково дозволено")
else:
    print("Доступ заборонено")

# Власний приклад (AI):
temperature = 25
if temperature > 30:
    print("Дуже жарко")
elif 20 <= temperature <= 30:
    print("Комфортна погода")
else:
    print("Холодно")

# цикл for
for i in range(5):
    print("i =", i)

# цикл while
counter = 3
while counter > 0:
    print("counter =", counter)
    counter -= 1

# Власний приклад (AI): сумування елементів списку
numbers = [4, 6, 1]
total = 0
for n in numbers:
    total += n
print("Сума списку:", total)


#Функції
def greet(name):
    return f"Привіт, {name}!"

print(greet("Роман"))

# Власний приклад (AI): функція для обчислення середнього значення
def avg(numbers):
    return sum(numbers) / len(numbers)

print("Середнє:", avg([10, 20, 30]))


#Робота зі списками та словниками
fruits = ["apple", "banana", "kiwi"]
fruits.append("orange")
print(fruits)

user = {"name": "Роман", "age": 18}
user["city"] = "Львів"
print(user)

# Власний приклад (AI): фільтрація списку
nums = [1, 2, 3, 4, 5, 6]
even = [n for n in nums if n % 2 == 0]
print("Парні числа:", even)


#Обробка помилок (try/except)
try:
    num = int("abc")
except ValueError:
    print("Помилка: не вдалося перетворити в число")

# Власний приклад (AI)
try:
    lst = []
    print(lst[3])
except IndexError:
    print("Помилка: індекс поза межами списку")


# запис
with open("data.txt", "w") as f:
    f.write("Hello Python\n")

# читання
with open("data.txt", "r") as f:
    print(f.read())

# Власний приклад (AI)
with open("numbers.txt", "w") as f:
    for i in range(1, 6):
        f.write(str(i) + "\n")


#Класи та об’єкти
class Car:
    def __init__(self, brand, speed):
        self.brand = brand
        self.speed = speed

    def info(self):
        return f"{self.brand} їде зі швидкістю {self.speed} км/год"

car = Car("BMW", 200)
print(car.info())

# Власний приклад (AI)
class Student:
    def __init__(self, name, grade):
        self.name = name
        self.grade = grade

    def show(self):
        return f"Студент {self.name}, оцінка: {self.grade}"

st = Student("Роман", 95)
print(st.show())


# lambda
square = lambda x: x * x
print(square(5))

# генератор
def countdown(n):
    while n > 0:
        yield n
        n -= 1

for num in countdown(3):
    print(num)

# Власний приклад (AI)
triple = lambda x: x * 3
print("Тричі:", triple(7))
