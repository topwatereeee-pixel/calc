import tkinter as tk
from tkinter import messagebox

def calculate():
    try:
        a = float(entry_a.get())
        b = float(entry_b.get())
        op = operation_var.get()

        if op == "+":
            result = a + b
        elif op == "-":
            result = a - b
        elif op == "*":
            result = a * b
        elif op == "/":
            if b == 0:
                messagebox.showerror("Error", "Cannot divide by zero")
                return
            result = a / b
        elif op == "^":
            result = a ** b
        else:
            messagebox.showerror("Error", "Unknown operation")
            return

        result_label.config(text=f"Result: {result}")

    except ValueError:
        messagebox.showerror("Error", "Invalid number input")

# Window
root = tk.Tk()
root.title("James & Jordy's Calculator")
root.geometry("300x260")
root.resizable(False, False)

# Inputs
tk.Label(root, text="First Number:").pack()
entry_a = tk.Entry(root)
entry_a.pack()

tk.Label(root, text="Second Number:").pack()
entry_b = tk.Entry(root)
entry_b.pack()

# Operation selector
tk.Label(root, text="Operation:").pack()
operation_var = tk.StringVar(value="+")
operations = ["+", "-", "*", "/", "^"]

for op in operations:
    tk.Radiobutton(root, text=op, variable=operation_var, value=op).pack()

# Calculate button
tk.Button(root, text="Calculate", command=calculate).pack(pady=10)

# Result label
result_label = tk.Label(root, text="Result: ")
result_label.pack()

root.mainloop()
