import tkinter as tk

# Create window
window = tk.Tk()
window.title("Simple Calculator")
window.geometry("500x600")

# Title
label = tk.Label(window, text="Put your numbers")
label.pack()

# Entry boxes
entry1 = tk.Entry(window)
entry1.pack()

entry2 = tk.Entry(window)
entry2.pack()

# Result label
result = tk.Label(window, text="Result: ")
result.pack()

# Functions
def add():
    num1 = int(entry1.get())
    num2 = int(entry2.get())
    result.config(text=f"Result: {num1 + num2}")

def subtract():
    num1 = int(entry1.get())
    num2 = int(entry2.get())
    result.config(text=f"Result: {num1 - num2}")

def multiply():
    num1 = int(entry1.get())
    num2 = int(entry2.get())
    result.config(text=f"Result: {num1 * num2}")

def divide():
    num1 = int(entry1.get())
    num2 = int(entry2.get())
    if num2 == 0:
        result.config(text="Cannot divide by zero!")
    else:
        result.config(text=f"Result: {num1 / num2}")

# Buttons
tk.Button(window, text="+",command=add).pack()
tk.Button(window, text="-",command=subtract).pack()
tk.Button(window, text="×",command=multiply).pack()
tk.Button(window, text="÷",command=divide).pack()

# Run the window
window.mainloop()