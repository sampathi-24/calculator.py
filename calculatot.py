import tkinter as tk

root = tk.Tk()
root.title("Calculator")

# Display
entry = tk.Entry(root, width=20, borderwidth=5, font=("Arial", 16))
entry.grid(row=0, column=0, columnspan=4)

# Functions
def button_click(number):
    current = entry.get()
    entry.delete(0, tk.END)
    entry.insert(0, current + str(number))

def button_clear():
    entry.delete(0, tk.END)

def button_equal():
    try:
        result = eval(entry.get())
        entry.delete(0, tk.END)
        entry.insert(0, result)
    except:
        entry.delete(0, tk.END)
        entry.insert(0, "Error")

# Buttons
buttons = [
    ('7', 1, 0), ('8', 1, 1), ('9', 1, 2), ('/', 1, 3),
    ('4', 2, 0), ('5', 2, 1), ('6', 2, 2), ('*', 2, 3),
    ('1', 3, 0), ('2', 3, 1), ('3', 3, 2), ('-', 3, 3),
    ('0', 4, 0), ('C', 4, 1), ('=', 4, 2), ('+', 4, 3)
]

for text, row, col in buttons:
    if text == 'C':
        cmd = button_clear
    elif text == '=':
        cmd = button_equal
    else:
        cmd = lambda t=text: button_click(t)

    tk.Button(root, text=text, width=5, height=2,
              command=cmd).grid(row=row, column=col)

root.mainloop()