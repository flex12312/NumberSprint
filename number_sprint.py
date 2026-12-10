import tkinter as tk
import random
import time

# Основные настройки и цвета
BG = "#101827"
BLUE = "#263B55"
GREEN = "#15803D"

# Переменные игры
next_number = 1
errors = 0
start_time = 0
record = None
running = False
buttons = []


def start_game():
    """Начинает новую игру и перемешивает числа."""
    global next_number, errors, start_time, running

    numbers = list(range(1, 26))
    random.shuffle(numbers)

    for i in range(25):
        buttons[i].config(text=numbers[i], bg=BLUE, state="normal")

    next_number = 1
    errors = 0
    start_time = time.perf_counter()
    running = True
    timer.config(text="Время: 0.00 с")
    status.config(text="Найди число 1  |  Ошибки: 0", fg="white")


def click(event):
    """Проверяет число на нажатой кнопке."""
    global next_number, errors, running, record

    if not running:
        return

    button = event.widget
    number = int(button.cget("text"))

    # Уже найденные числа не учитываем.
    if number < next_number:
        return

    if number == next_number:
        button.config(bg=GREEN, state="disabled")
        next_number += 1
        status.config(text=f"Найди число {next_number}  |  Ошибки: {errors}", fg="white")
    else:
        errors += 1
        status.config(text=f"Ищи {next_number}!  |  Ошибки: {errors}", fg="#FCA5A5")

    # Все 25 чисел найдены — заканчиваем игру.
    if next_number == 26:
        running = False
        result = time.perf_counter() - start_time
        timer.config(text=f"Время: {result:.2f} с")
        status.config(text=f"Готово! Ошибки: {errors}", fg="#86EFAC")

        # Рекорд засчитывается только без ошибок.
        if errors == 0 and (record is None or result < record):
            record = result
            best.config(text=f"Рекорд: {record:.2f} с")
            status.config(text="Новый рекорд!", fg="#86EFAC")


def update_timer():
    """Обновляет секундомер каждые 100 миллисекунд."""
    if running:
        elapsed = time.perf_counter() - start_time
        timer.config(text=f"Время: {elapsed:.2f} с")
    root.after(100, update_timer)


# Создаём главное окно
root = tk.Tk()
root.title("Числовой спринт")
root.resizable(False, False)
root.config(bg=BG)

tk.Label(root, text="ЧИСЛОВОЙ СПРИНТ", font=("Arial", 22, "bold"),
         bg=BG, fg="white").pack(pady=(24, 4))
tk.Label(root, text="Нажимай числа от 1 до 25 по порядку",
         font=("Arial", 11), bg=BG, fg="#94A3B8").pack()

timer = tk.Label(root, text="Время: 0.00 с", font=("Arial", 24, "bold"),
                 bg=BG, fg="white")
timer.pack(pady=(16, 2))
best = tk.Label(root, text="Рекорд: —", font=("Arial", 12), bg=BG, fg="#86EFAC")
best.pack(pady=(0, 16))

# Создаём игровое поле из 25 кнопок
field = tk.Frame(root, bg=BG)
field.pack(padx=20)
for i in range(25):
    button = tk.Button(field, text="—", width=4, height=2,
                       font=("Arial", 17, "bold"), bg=BLUE, fg="white",
                       activebackground="#385777", activeforeground="white",
                       disabledforeground="white", relief="flat", bd=0,
                       highlightthickness=0, cursor="hand2")
    button.grid(row=i // 5, column=i % 5, padx=4, pady=4)
    button.bind("<Button-1>", click)
    buttons.append(button)

status = tk.Label(root, text="Нажми «Новая игра»", font=("Arial", 13),
                  bg=BG, fg="white")
status.pack(pady=(16, 12))
tk.Button(root, text="Новая игра", command=start_game,
          font=("Arial", 13, "bold"), bg="#2563EB", fg="white",
          activebackground="#1D4ED8", activeforeground="white",
          relief="flat", bd=0, highlightthickness=0,
          cursor="hand2", width=18, pady=10).pack(pady=(0, 24))

update_timer()
root.mainloop()
