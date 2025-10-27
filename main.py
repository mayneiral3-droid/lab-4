import random
import time


def  train():

    n = int(input("Введите количество примеров: "))

    correct_answers = 0
    total_time = 0


    for i in range(n):
        a = random.randint(2, 9)
        b = random.randint(2, 9)
        correct_result = a * b

        start_time = time.time()


        for _ in range(100):
            try:
                user_answer = int(input(f"{a} × {b} = "))
                break
            except ValueError:
                print("Пожалуйста, введите целое число!")

        time_spent = time.time() - start_time
        total_time += time_spent

        if user_answer == correct_result:
            print(f"Верно! (Время: {time_spent:.1f} сек)")
            correct_answers += 1
        else:
            print(f"Неверно! Правильно: {correct_result} (Время: {time_spent:.1f} сек)")


    print("\n---")
    print("СТАТИСТИКА:")
    print("---")
    print(f"Общее время, затраченное на ответы: {total_time:.1f} сек.")
    print(f"Среднее время на один пример: {total_time / n:.1f} сек.")
    print(f"Количество правильных ответов: {correct_answers}")
    print(f"Процент правильных ответов: {(correct_answers / n) * 100:.1f}%")





train()