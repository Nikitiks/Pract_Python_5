# 1) Створіть дескриптор PositiveValue, який:
#    Дозволяє встановлювати лише додатні числа. Використайте цей дескриптор у класі BankAccount для перевірки балансу рахунку.
#    Додайте можливість створити об’єкт BankAccount із заданим ім’ям власника та початковими коштами.
#    Якщо спробувати встановити від’ємне значення або нуль — викидається ValueError.

# Додайте ще один дескриптор Name для перевірки імені власника:
# - Ім’я має бути рядком.
# - Ім’я має містити лише літери та починатися з великої.

class PositiveValue:
    def __get__(self, instance, owner):
        return instance.__value
        
    def __set__(self, instance, value):
        if(value <= 0):
            print(f"Invalid value: negative {value}")
            raise ValueError()
        else:
         instance.__value = value

class Name:
    def __get__(self, instance, owner):
        return instance.__name
    def __set__(self, instance, value):
         if(type(value) == str and value[0].isupper()):
            instance.__name = value
         else:
            raise ValueError()
         
class BankAccount:
   name = Name()
   value = PositiveValue()

   def __init__(self,name,value):
       self.name = name
       self.value = value

# ba = BankAccount("ik",1000)
# print(ba.name)

# 2) Створіть дескриптор LogDescriptor, який:
#    Логує кожен доступ до атрибута, включаючи читання та запис.

class LogDescriptor:
    def __get__(self, instance, owner):
        print(f"Get value {instance.__value}")
        return instance.__value
    def __set__(self, instance, value):
        print(f"Set value {value}")
        instance.__value = value



# 3) Напишіть метаклас, який не дозволяє створювати класи з атрибутами, що починаються з підкреслення.
#    Якщо клас містить такі атрибути, метаклас має викидати виняток.
#    Реалізуйте метаклас, який перевіряє атрибути класу на відповідність цьому обмеженню.
#    Напишіть кілька класів з атрибутами, що починаються з підкреслення, і переконайтеся, що буде викинуто виняток.

class ValidateField(type):
    def __new__(cls, name, bases, namespace, /, **kwds):
        for field in namespace:
            if (field.startswith("_") and not (field.startswith("__") and field.endswith("__"))):
                raise Exception(f"Invalid name field: {field}")
            
        return super().__new__(cls,name, bases, namespace)

# class Class1(metaclass = ValidateField):
#     __field:str = "hello"

# class Class2(metaclass = ValidateField):
#     _field:int = 10



# 4) Створіть метаклас, який автоматично додає в кожен клас метод hello(), який виводить рядок "Hello from <ім’я класу>".
#    Реалізуйте метаклас, який додає метод hello() в кожен клас.
#    Напишіть кілька класів, що використовують цей метаклас, і викличте метод hello() для кожного класу.

class MetaClassHello(type):
    def __new__(cls, name, bases, namespace, /, **kwds):
        class_ = super().__new__(cls, name, bases, namespace)
        class_.hello = lambda self : print(f"Hello from {name}")
        return class_

class Class3(metaclass=MetaClassHello):
    pass

Class3().hello()


# 5) Напишіть метаклас, який не дозволяє класам наслідувати інші класи, якщо в імені батьківського класу є підрядок "Forbidden".
#    Реалізуйте метаклас, який перевіряє ім’я батьківського класу та забороняє наслідування від класів із підрядком "Forbidden" в імені.
#    Напишіть кілька класів із цим метакласом і спробуйте створити клас, що наслідується від забороненого класу.

class MetaClassValidateBaseName(type):
    def __new__(cls, name, bases, namespace, /, **kwds):
        for base in bases:
            if("Forbidden" in base.__name__):
                raise Exception("Invalid base name")
        return super().__new__(cls,name, bases, namespace)

# class ClassForbidden():
#     pass

# class Class4(ClassForbidden ,metaclass= MetaClassValidateBaseName):
#     pass

class ClassBase():
    pass

class Class5(ClassBase, metaclass= MetaClassValidateBaseName):
    pass

# 6) Створіть метаклас, який перевіряє, що кожен атрибут класу є рядком. Якщо атрибут не є рядком — викидайте виняток.
#    Реалізуйте метаклас, який перевіряє тип атрибутів класу.
#    Напишіть клас із атрибутами різних типів (наприклад, рядками та числами) і переконайтеся, що метаклас викидає виняток, якщо тип атрибута некоректний.

# 7) Створіть протокол Shape, який вимагає реалізації методу area() для обчислення площі фігури. Реалізуйте кілька класів, таких як Circle, Rectangle і Triangle, які будуть реалізовувати цей протокол.
#    Напишіть функцію, яка приймає об’єкти, що реалізують протокол Shape, і виводить їх площу.
#    Протокол Shape має містити метод area().
#    Класи Circle, Rectangle і Triangle повинні реалізовувати метод area(), відповідний їхній геометричній формі.
#    Функція print_area() має приймати об’єкт, що реалізує протокол Shape, і виводити площу.

# 8) Створіть протокол Serializable, який вимагає реалізації методу serialize(). Реалізуйте два класи: Person і Book, які будуть реалізовувати цей метод для перетворення об’єктів у рядковий формат JSON.
#    Протокол Serializable має містити метод serialize().
#    Класи Person і Book повинні реалізовувати метод serialize(), що повертає рядок у форматі JSON.
#    Напишіть функцію serialize_object(), яка прийматиме об’єкт і викликатиме його метод serialize().
