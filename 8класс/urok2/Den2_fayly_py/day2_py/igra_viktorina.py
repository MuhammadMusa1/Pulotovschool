print("=== Викторина «Знаток Таджикистана» ===")
score = 0

answer = input("1. Столица Таджикистана? ")
if answer == "Душанбе":
    print("Верно!")
    score = score + 1
else:
    print("Нет. Правильно: Душанбе")

answer = input("2. Как называется валюта Таджикистана? ")
if answer == "сомони":
    print("Верно!")
    score = score + 1
else:
    print("Нет. Правильно: сомони")

answer = int(input("3. Сколько будет 12 * 12? "))
if answer == 144:
    print("Верно!")
    score = score + 1
else:
    print("Нет. Правильно: 144")

print()
print("Твой счёт:", score, "из 3")
if score == 3:
    print("Ты настоящий знаток!")
else:
    print("Неплохо! Сыграй ещё раз.")
