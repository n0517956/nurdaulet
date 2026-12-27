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
    f = c * 9 / 5 +32
    label_result.config(text=f"Результат: {f:g} "F")

tk.Label(root, text="Введите температуру").grid(column=0, row = 0, padx=10,pady = 10)
entry_c = tk.Entry(root)
entry_c.grid(row=0)
Entry = tk.Entry(root).grid(column=0, row = 0,padx = 10, pady= 10 )

root.mainloop()