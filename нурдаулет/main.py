# from datetime import date, datetime
# today = date.today()
# now = datetime.now()
# print("Сегодня:", today)
# print("Время:", now.strftime("%d.%m.%Y %H:%M"))

# from datetime import date,  datetime , timedelta
# birth_str = input("Введите вашу дату рождения(ДД,ММ,ГГГГ): ")
# birth_date = datetime.strptime(birth_str, "%d.%m.%Y").date()
# today = date.today()
# days.lived = (today - birth_date).days()
# print(f"Ты прожил вот столько дней: {days}")


# from datetime import datetime
# def parse_date(s):
#     try:
#         return datetime.strptime(s, "%d.%m.%Y").date()
#     except ValueError:
#         return None
# print(parse_date("15.01.2025"))
# print(parse_date("2025/01/15"))


# import tkinter as tk
# root = tk.Tk()
# root.title("Заголовок")
# root.geometry("520x620+200+100")
# root.minsize(400,500)
# root.maxsize(1000,900)
# root.configure(bg="#dd1717")

# def on_click():
#     global counter
#     counter += 1
#     label.config(text=f"Нажато: {counter} раз")

# def on_reset():
#     global counter
#     counter = 0
#     label.config(text="Нажато: 0 раз")
    
# label = tk.Label(
#     root,
#     text="привет!, Нажми кнопку ниже.",
#     font=("Arial", 16),
#     bg="#080707",
#     fg="#F7F4F4"
# )
# label.pack(pady=(80,20))

# def on_click():
#     global counter
#     counter += 1
#     button.config(text=f"Нажато: {counter} раз")

# def on_reset():
#     global counter
#     counter = 0
#     button.config(text="Нажато: 0 раз")

# button = tk.Button(
#     root,
#     text="Нажми на меня",
#     font=("Arial", 12),
#     command=on_click,
#     width=15,
#     bg="#1014D4",
#     fg="white",
#     activebackground="#F80BEC",
#     activeforeground="white",
#     relief="flat",
#     cursor="hand2"
# )
# button.pack()
# root.mainloop()

import tkinter as tk
from tkinter import messagebox
root = tk.Tk()
root.title("Температура")
root.geometry("520x620+200+100")
root.minsize(400,500)
root.maxsize(1000,900)
root.configure(bg="#faf9f9")

def on_add():
    try:
        a = float(entry_a.get())
        b = float(entry_b.get())
    except ValueError:
        messagebox.showerror("Ошибка", "Введите числа!")
        return
root.mainloop()