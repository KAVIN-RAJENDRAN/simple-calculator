import tkinter as tk
import math

# Function to update the input field
def click_button(value):
    current = entry.get()
    entry.delete(0, tk.END)
    entry.insert(0, current + value)

# Function to clear the input field
def clear():
    entry.delete(0, tk.END)

# Function to calculate the result
def calculate():
    try:
        result = eval(entry.get())
        entry.delete(0, tk.END)
        entry.insert(0, str(result))
    except ZeroDivisionError:
        entry.delete(0, tk.END)
        entry.insert(0, "Error")
    except:
        entry.delete(0, tk.END)
        entry.insert(0, "Invalid")

# Function for advanced operations
def advanced(op):
    try:
        value = float(entry.get())
        if op == "sqrt":
            result = math.sqrt(value)
        elif op == "log":
            result = math.log10(value)
        elif op == "sin":
            result = math.sin(math.radians(value))
        elif op == "cos":
            result = math.cos(math.radians(value))
        elif op == "tan":
            result = math.tan(math.radians(value))
        elif op == "fact":
            result = math.factorial(int(value))
        entry.delete(0, tk.END)
        entry.insert(0, str(result))
    except:
        entry.delete(0, tk.END)
        entry.insert(0, "Invalid")

# Create main window
root = tk.Tk()
root.title("Calculator App")

# Entry field
entry = tk.Entry(root, width=25, font=('Arial', 18), borderwidth=5, relief="ridge")
entry.grid(row=0, column=0, columnspan=4, pady=10)

# Button layout
buttons = [
    ('7', 1, 0), ('8', 1, 1), ('9', 1, 2), ('/', 1, 3),
    ('4', 2, 0), ('5', 2, 1), ('6', 2, 2), ('*', 2, 3),
    ('1', 3, 0), ('2', 3, 1), ('3', 3, 2), ('-', 3, 3),
    ('0', 4, 0), ('.', 4, 1), ('+', 4, 2), ('=', 4, 3)
]

for (text, row, col) in buttons:
    if text == '=':
        tk.Button(root, text=text, width=5, height=2, font=('Arial', 14),
                  command=calculate).grid(row=row, column=col, padx=5, pady=5)
    else:
        tk.Button(root, text=text, width=5, height=2, font=('Arial', 14),
                  command=lambda t=text: click_button(t)).grid(row=row, column=col, padx=5, pady=5)

# Advanced function buttons
adv_buttons = [
    ('C', clear), ('√', lambda: advanced("sqrt")), ('log', lambda: advanced("log")),
    ('sin', lambda: advanced("sin")), ('cos', lambda: advanced("cos")), ('tan', lambda: advanced("tan")),
    ('x!', lambda: advanced("fact"))
]

row = 5
col = 0
for (text, cmd) in adv_buttons:
    tk.Button(root, text=text, width=5, height=2, font=('Arial', 14), command=cmd).grid(row=row, column=col, padx=5, pady=5)
    col += 1
    if col > 3:
        col = 0
        row += 1

# Run the main loop
root.mainloop()
