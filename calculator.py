с = print('Какая функция вам нужна?')
a = input()
while a != 'да':
    print('Введите числа')
    m = int(input())
    n = int(input())
    if a == 'сумма' or a == '+':
        z = m + n
        print(z)
    elif a == 'разность' or a == '-':
        z = m - n
        print(z)
    elif a == 'умножение' or a == '*':
        z = m * n
        print(z)
    elif a == 'возведение в степень' or a == '**':
        z = m ** n
        print(z)
    elif a == 'деление' or a == '/':
          if n == 0:
              print('ОШИБКА! На 0 делить нельзя')
          else:
              print('нацело?')
              a1 = input()
              if a1 == 'да':
                  z = m // n 
              else:
                  z = m / n
              print(z)
    elif a == 'корень':
        print('у какого из чисел надо найти корень?')
        b = input()
        if b == 'у первого' or b == 'из первого':
            print(m ** 0.5)
        elif b == 'у второго' or b == 'из второго':
            print(n ** 0.5)
    elif a == 'остаток от деления':
        z = m % n
        print(z)
    print('Это все? Введите "да" для выхода')
    a2 = input()
    if a2 == 'да':
        print('')
    else:
        print('Какая функция вам нужна?')
    a = input()
