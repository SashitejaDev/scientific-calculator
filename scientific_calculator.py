import tkinter as tk
import math

# ---------- MAIN WINDOW ----------
root = tk.Tk()
root.title("Scientific Calculator")
root.geometry("420x520")
root.configure(bg="#2b2b2b")
root.resizable(False, False)

expression = ""

# ---------- FUNCTIONS ----------
def press(value):
    global expression
    expression += str(value)
    display.set(expression)

def clear():
    global expression
    expression = ""
    display.set("")

def backspace():
    global expression
    expression = expression[:-1]
    display.set(expression)

def calculate():
    global expression
    try:
        result = eval(expression)
        expression = str(result)
        display.set(expression)
    except:
        display.set("Error")
        expression = ""

def scientific(func):
    global expression
    try:
        value = float(expression)
        if func == "sin":
            expression = str(math.sin(math.radians(value)))
        elif func == "cos":
            expression = str(math.cos(math.radians(value)))
        elif func == "tan":
            expression = str(math.tan(math.radians(value)))
        elif func == "log":
            expression = str(math.log10(value))
        elif func == "ln":
            expression = str(math.log(value))
        elif func == "sqrt":
            expression = str(math.sqrt(value))
        elif func == "square":
            expression = str(value ** 2)
        elif func == "fact":
            expression = str(math.factorial(int(value)))
        display.set(expression)
    except:
        display.set("Error")
        expression = ""

# ---------- DISPLAY ----------
display = tk.StringVar()
entry = tk.Entry(
    root, textvariable=display, font=("Arial", 24),
    bg="black", fg="white", bd=0, justify="right"
)
entry.pack(fill="x", ipady=15, pady=10, padx=10)

# ---------- BUTTON STYLE ----------
btn_bg = "#3c3f41"
btn_fg = "white"
btn_blue = "#2979ff"

def btn(text, row, col, cmd, bg=btn_bg):
    tk.Button(
        frame, text=text, command=cmd,
        width=6, height=2,
        font=("Arial", 12),
        bg=bg, fg=btn_fg, bd=0
    ).grid(row=row, column=col, padx=5, pady=5)

# ---------- BUTTON FRAME ----------
frame = tk.Frame(root, bg="#2b2b2b")
frame.pack()

# ---------- ROW 0 ----------
btn("C", 0, 0, clear)
btn("π", 0, 1, lambda: press(math.pi))
btn("√", 0, 2, lambda: scientific("sqrt"))
btn("x²", 0, 3, lambda: scientific("square"))
btn("%", 0, 4, lambda: press("/100"))
btn("⌫", 0, 5, backspace)

# ---------- ROW 1 ----------
btn("log", 1, 0, lambda: scientific("log"))
btn("sin", 1, 1, lambda: scientific("sin"))
btn("exp", 1, 2, lambda: press("**"))
btn("^", 1, 3, lambda: press("**"))
btn("±", 1, 4, lambda: press("-"))
btn("÷", 1, 5, lambda: press("/"))

# ---------- ROW 2 ----------
btn("ln", 2, 0, lambda: scientific("ln"))
btn("cos", 2, 1, lambda: scientific("cos"))
btn("7", 2, 2, lambda: press(7))
btn("8", 2, 3, lambda: press(8))
btn("9", 2, 4, lambda: press(9))
btn("×", 2, 5, lambda: press("*"))

# ---------- ROW 3 ----------
btn("n!", 3, 0, lambda: scientific("fact"))
btn("tan", 3, 1, lambda: scientific("tan"))
btn("4", 3, 2, lambda: press(4))
btn("5", 3, 3, lambda: press(5))
btn("6", 3, 4, lambda: press(6))
btn("-", 3, 5, lambda: press("-"))

# ---------- ROW 4 ----------
btn("rad", 4, 0, lambda: None)
btn("1", 4, 2, lambda: press(1))
btn("2", 4, 3, lambda: press(2))
btn("3", 4, 4, lambda: press(3))
btn("+", 4, 5, lambda: press("+"))

# ---------- ROW 5 ----------
btn("deg", 5, 0, lambda: None)
btn("0", 5, 2, lambda: press(0))
btn(".", 5, 3, lambda: press("."))
btn("=", 5, 5, calculate, bg=btn_blue)

root.mainloop()
