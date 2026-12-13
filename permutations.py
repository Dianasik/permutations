#!/usr/bin/env python3
# -*- coding: utf-8 -*-

import sys
from math import factorial

# возврат номера перестановки word среди всех перестановок alphabet
def perm_to_number(word, alphabet):
    n = len(alphabet)
    # список использованных символов
    used = [False] * n
    
    # словарь: символ -> его позиция в алфавите
    index_of = {}
    for idx, ch in enumerate(alphabet):
        index_of[ch] = idx

    number = 0

    # i - позиция в слове, ch - символ
    for i, ch in enumerate(word):
        pos = index_of[ch]
        # счётчик неиспользованных символов меньше текущего
        smaller = 0
        for j in range(pos):
            if not used[j]:
                smaller += 1
        number += smaller * factorial(n - 1 - i)
        used[pos] = True

    return number

# возврат перестановки alphabet имеющей номер number
def number_to_perm(number, alphabet):
    n = len(alphabet)
    # список доступных символов
    available = list(alphabet)
    result = []

    for i in range(n):
        # блок из подряд идущих символов с одинаковым префиксом
        block_size = factorial(n - 1 - i)
        # индекс символа из неиспользованных
        idx = number // block_size
        # новый номер внутри блока
        number %= block_size
        # убрать из списка доступных символ с индексом idx
        # добавить этот символ в конец результата
        result.append(available.pop(idx))

    return ''.join(result)

# считывание и проверка алфавита
def read_alphabet():
    while True:
        raw = input("Введите алфавит: ").strip()
        if not raw:
            print(" Ошибка: алфавит не может быть пустым.")
            continue
        if len(set(raw)) != len(raw):
            seen = set()
            dups = []
            for ch in raw:
                if ch in seen and ch not in dups:
                    dups.append(ch)
                seen.add(ch)
            print(" Ошибка: в алфавите есть повторяющиеся символы", dups, ".")
            continue
        return raw

# считывание и проверка слова-перестановки
def read_word(alphabet):
    n = len(alphabet)
    while True:
        word = input("Введите перестановку (длина " + str(n) + \
                     ", символы из " + alphabet + "): ").strip()
        if not word:
            print(" Ошибка: слово не может быть пустым.")
            continue
        if len(word) != n:
            print(" Ошибка: длина слова должна быть " + str(n) + \
                  ", а введено " + str(len(word)) + ".")
            continue
        # проверка на наличие всех символов слова в алфавите
        bad = []
        for ch in word:
            if ch not in alphabet and ch not in bad:
                bad.append(ch)
        if bad:
            print(" Ошибка: символы", bad, "отсутствуют в алфавите", \
                  alphabet, ".")
            continue
        # проверка на отсутствие повторов
        if len(set(word)) != len(word):
            seen = set()
            dups = []
            for ch in word:
                if ch in seen and ch not in dups:
                    dups.append(ch)
                seen.add(ch)
            print(" Ошибка: в слове есть повторяющиеся символы:", dups, ".")
            continue
        return word

# считывание и проверка номера перестановки
def read_number(alphabet):
    n = len(alphabet)
    max_number = factorial(n) - 1
    while True:
        raw = input("Введите номер перестановки (целое от 0 до " + \
                    str(max_number) + "): ").strip()
        if not raw:
            print(" Ошибка: номер не может быть пустым.")
            continue
        try:
            num = int(raw)
        except ValueError:
            print(" Ошибка: " + raw + " не является целым числом.")
            continue
        if num < 0:
            print(" Ошибка: номер должен быть >= 0, а введено", num, ".")
            continue
        if num > max_number:
            print(" Ошибка: номер", num, "превышает максимум", \
                  max_number, ".")
            continue
        return num

def main():
    print("Перестановки: слово <-> номер")
    print()

    alphabet = read_alphabet()
    n = len(alphabet)
    total = factorial(n)
    print()
    print("Алфавит: " + alphabet + " (длина " + str(n) + \
          "), всего перестановок: " + str(total))
    print("Номера от 0 до " + str(total - 1) + ".")

    while True:
        print()
        print("Меню:")
        print(" 1 - слово -> номер")
        print(" 2 - номер -> слово")
        print(" 3 - выйти")

        choice = input("Выбор: ").strip()

        if choice == "1":
            word = read_word(alphabet)
            num = perm_to_number(word, alphabet)
            print(" Перестановка: " + word)
            print(" Номер перестановки: " + str(num))
        elif choice == "2":
            num = read_number(alphabet)
            word = number_to_perm(num, alphabet)
            print(" Номер перестановки: " + str(num))
            print(" Перестановка: " + word)
        elif choice == "3":
            print("Выход.")
            break
        else:
            print(" Ошибка: '" + choice + "' неверный пункт меню. " + \
                  "Введите 1, 2 или 3.")
            print()

# точка входа
if __name__ == "__main__":
    try:
        main()
    except (KeyboardInterrupt, EOFError):
        print()
        print("Прервано пользователем.")
        sys.exit(0)
