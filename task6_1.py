def average_num(list_num: list) -> float:
    for ind, el in enumerate(list_num):
        if not isinstance(el, int | float):
            try:
                list_num[ind] = int(el)
            except:
                return "Bad request"
    return round(sum(list_num) / len(list_num), 2)


assert average_num([1, 1]) == 1
assert average_num([2.5, 3.5]) == 3
assert average_num([1, 2, 3]) == 2
assert average_num([-5, 5]) == 0
assert average_num([-10, -20]) == -15
assert average_num([10, "20", 30]) == 20
assert average_num([1, 2, 4]) == 2.33
assert average_num([0, 0, 0]) == 0
assert average_num([10, "abc"]) == "Bad request"
assert average_num([None, 5]) == "Bad request"

print("Все тесты пройдены успешно!")
