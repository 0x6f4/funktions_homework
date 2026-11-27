def str1(string: str) -> int:
    """ Напишіть функцію, яка приймає рядок і повертає його довжину.
    Args:
        string: str

    return: len(string)
    """
    return len(string)

def str2(string1: str, string2: str) -> str:
    """Створіть функцію, яка приймає два рядки і повертає об'єднаний рядок.
    Args:
        string1: str
        string2: str

    return: string1 + string2
    """
    return string1 + string2

def high2(int1: int| float) -> float|int:
    """Реалізуйте функцію, яка приймає число і повертає його квадрат.
    Args:
        int1: int / float

    return: int1 ** 2
    """
    return int1 ** 2

def summ(int1: int| float, int2: int|float) -> float|int:
    """Створіть функцію, яка приймає два числа і повертає їхню суму.
    Args:
        int1: int / float
        int2: int/ float

    return: int1 + int2
    """
    return int1 + int2

def proz_zal(int1: int, int2: int) -> list[int]:
    """Створіть функцію яка приймає 2 числа типу int, виконує операцію ділення та повертає чілу частину і залишок.

    Args:
        int1: int
        int2: int

    return: [int2 // int1, int1 % int2]
    """
    return [int2 // int1, int1 % int2]

def lists1(list1: list[float]) -> float:
    """Напишіть функцію для обчислення середнього значення списку чисел.
    Args:
        list1: list[float | int]

    return: sum(list1) / len(list1)
    """
    return sum(list1) / len(list1)

def lists2(list1: list[float], list2: list[float] ) -> list:
    """Реалізуйте функцію, яка приймає два списки і повертає список, який містить спільні елементи обох списків.

    Args:
        list1: list[float / int]
        list2: list[float / int]

    return:  result = []
             for i in list1:
                if i in list2 and i not in result:
                    result.append(i)
             return result
    """
    result = []
    for i in list1:
        if i in list2 and i not in result:
            result.append(i)

    return result

def dict1(dict1: dict):
    """Створіть функцію, яка приймає словник і виводить всі ключі цього словника.
    Args:
        dict1: dict
    print: всі ключі
    """
    for i in dict1:
        print(i)

def dict2(dict1: dict, dict2: dict) -> dict:
    """ Реалізуйте функцію, яка приймає два словники і повертає новий словник, який є об'єднанням обох словників.
     Args:
         dict1: dict
         dict2: dict
     return: result = dict1 | dict2
             return result
     """
    result = dict1 | dict2
    return result

def set1(set1: set, set2: set) -> set:
    """Напишіть функцію, яка приймає дві множини і повертає їхнє об'єднання.
    Args:
        set1: set
        set2: set
    return: set1 | set2
    """
    return set1 | set2

def set2(set1: set, set2: set) -> bool:
    """Створіть функцію, яка перевіряє, чи є одна множина підмножиною іншої.
    Args:
        set1: set
        set2: set
    return: set1.issubset(set2)
    """
    return set1.issubset(set2)

def umovni1(numb: int) -> str:
    """Реалізуйте функцію, яка приймає число і виводить "Парне", якщо число парне, і "Непарне", якщо непарне.
    Args:
        numb: int
    return: return "Парне" if numb % 2 == 0 else "Непарне"
    """
    return "Парне" if numb % 2 == 0 else "НЕпарне"

def umovni2(numbers: list[int]) -> list:
    """Створіть функцію, яка приймає список чисел і повертає новий список, що містить тільки парні числа.
    Args:
        numbers: list[int]
    return: result = []
            for i in numbers:
                if i % 2 == 0:
                    result.append(i)
            return result
    """
    result = []
    for i in numbers:
        if i % 2 == 0:
            result.append(i)
    return result

lambdafunc = lambda i: "Парне" if i % 2 == 0 else "непарне"
