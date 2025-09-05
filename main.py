import random
number = random.randint(1, 15)
popitka = 0


while True:
    user_guess = int(input("Введи своё предположение: "))
    popitka += 1
    try:
        if user_guess < number:
                print("Загаданное число больше.")
        elif user_guess > number:
                print("Загаданное число меньше.")
        else:
                print("Правильно! Ты угадал число:", number,"Попытки: ", popitka)
                break
    except ValueError:
            print("Это не число. Повтори попытку.")



        

