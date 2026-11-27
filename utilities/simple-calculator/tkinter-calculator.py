import re
import tkinter as tk

# "e" is allowed because very large and very small results are shown as 1e+16 or 5e-05
ALLOWED_CHARACTERS = set("0123456789+-*/.() e")

def button_click(value):
    current = entry.get()
    if current == "Error":
        current = ""
    entry.delete(0, tk.END)
    entry.insert(tk.END, current + str(value))

def clear_entry():
    entry.delete(0, tk.END)

def backspace():
    current = entry.get()
    if current == "Error":
        current = ""
    entry.delete(0, tk.END)
    entry.insert(tk.END, current[:-1])

def evaluate():
    try:
        expression = entry.get()
        if not set(expression) <= ALLOWED_CHARACTERS:
            raise ValueError("Only numbers and + - * / are allowed")
        # "**" is a power: 9**9**9 is so large that the window would freeze
        if "**" in expression or "//" in expression:
            raise ValueError("Only numbers and + - * / are allowed")
        # Python rejects numbers such as 07, which appear when a digit follows a result of 0
        expression = re.sub(r"(?<![\d.])0+(?=\d)", "", expression)
        result = eval(expression)
        if not isinstance(result, (int, float)):
            raise ValueError("Not a number")
        if isinstance(result, float):
            # Hide rounding noise such as 0.1 + 0.2 = 0.30000000000000004;
            # adding 0.0 turns -0.0 into 0.0
            result = float(f"{result:.15g}") + 0.0
        entry.delete(0, tk.END)
        entry.insert(tk.END, str(result))
    except Exception:
        entry.delete(0, tk.END)
        entry.insert(tk.END, "Error")

root = tk.Tk()
root.title("Simple - Calculator")
root.geometry("400x500")
root.config(bg="#282c35")  

entry = tk.Entry(root, width=20, font=('Arial', 20), justify=tk.RIGHT, bd=10)
entry.grid(row=0, column=0, columnspan=4, padx=10, pady=10, ipady=20)  

# Buttons
buttons = [
    '7', '8', '9', '/',
    '4', '5', '6', '*',
    '1', '2', '3', '-',
    '0', '.', '=', '+'
]

row_val = 1
col_val = 0

for button in buttons:
    tk.Button(
        root, text=button, padx=20, pady=20, font=('Arial', 16),
        command=lambda b=button: button_click(b) if b != '=' else evaluate(),
        bg="#61dafb", 
        fg="#282c35"   
    ).grid(row=row_val, column=col_val, sticky="nsew")  
    col_val += 1
    if col_val > 3:
        col_val = 0
        row_val += 1

tk.Button(
    root, text='C', padx=20, pady=20, font=('Arial', 16),
    command=clear_entry, bg="#ff6b6b", fg="#282c35"
).grid(row=row_val, column=col_val, sticky="nsew")
col_val += 1
tk.Button(
    root, text='⌫', padx=20, pady=20, font=('Arial', 16),
    command=backspace, bg="#ff6b6b", fg="#282c35"
).grid(row=row_val, column=col_val, sticky="nsew")

for i in range(1, 6):
    root.grid_rowconfigure(i, weight=1)

for i in range(4):
    root.grid_columnconfigure(i, weight=1)

# Pressing Enter works like the "=" button
root.bind("<Return>", lambda event: evaluate())
root.bind("<KP_Enter>", lambda event: evaluate())

# Main loop
root.mainloop()