import tkinter as tk


root = tk.Tk()
root.title("Tkinter Calculator")
root.geometry("300x400")


entry = tk.Entry(root, width=16, font=("Arial", 24), borderwidth=5, relief="ridge", justify="right")
entry.grid(row=0, column=0, columnspan=4, padx=10, pady=10)


def click(number):
    current = entry.get()
    entry.delete(0, tk.END)
    entry.insert(0, current + str(number))

def clear():
    entry.delete(0, tk.END)

def calculate():
    try:
        result = eval(entry.get())
        entry.delete(0, tk.END)
        entry.insert(0, str(result))
    except:
        entry.delete(0, tk.END)
        entry.insert(0, "Error")


def create_button(text, row, col, command):
    button = tk.Button(root, text=text, width=5, height=2, font=("Arial", 16), command=command)
    button.grid(row=row, column=col, padx=5, pady=5)

create_button("7", 1, 0, lambda: click(7))
create_button("8", 1, 1, lambda: click(8))
create_button("9", 1, 2, lambda: click(9))
create_button("/", 1, 3, lambda: click("/"))

create_button("4", 2, 0, lambda: click(4))
create_button("5", 2, 1, lambda: click(5))
create_button("6", 2, 2, lambda: click(6))
create_button("*", 2, 3, lambda: click("*"))

create_button("1", 3, 0, lambda: click(1))
create_button("2", 3, 1, lambda: click(2))
create_button("3", 3, 2, lambda: click(3))
create_button("-", 3, 3, lambda: click("-"))

create_button("0", 4, 0, lambda: click(0))
create_button("C", 4, 1, clear)
create_button("=", 4, 2, calculate)
create_button("+", 4, 3, lambda: click("+"))

root.mainloop()