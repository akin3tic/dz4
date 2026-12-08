def count_digit(number, digit):
    if number < 10:
        if number == digit:
            return 1
        else:
            return 0
    if number % 10 == digit:
        return 1 + count_digit(number // 10 , digit)
    else:
        return 0 + count_digit(number // 10 , digit)
number = int(input('Введите число: '))
digit = int(input('Введите цифру: '))
print('Цифра встречается:',count_digit(number, digit),'раз')