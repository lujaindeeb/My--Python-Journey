import tkinter as tk
window =tk.Tk()
window.title("Smart Calculator")
window.geometry("500x650")
window.configure(bg="#ed94e5")
title= tk.Label(
    window,text="Smart Calculator",
    font=("Arial", 20, "bold"),
  bg="#ed94e5",
    fg="white"
)
title.pack(pady=5) 
display = tk.Entry(
    window,
    font=("Arial", 25),
    justify="right",
    width=15
)
display.pack(pady=10)
def click(number):
    display.insert(tk.END,number)
def clear():
    display.delete(0,tk.END) 
def calculate():
    expression = display.get()
    try:
        if "+" in expression:
            a,b= expression.split("+")
            result=float(a)+float(b)
            clear()
            display.insert(tk.END, result)
        elif "-" in expression:
            a,b= expression.split("-")
            clear()
            result=float(a)-float(b)
            clear() 
            display.insert(tk.END, result)
        elif "×" in expression:
                a,b= expression.split("×")
                clear()
                result=float(a)*float(b)
                clear() 
                display.insert(tk.END, result)
        elif "÷" in expression:
            a, b = expression.split("÷")

            if float(b) == 0:
                clear()
                display.insert(tk.END, "Cannot divide by zero")
            else:
                result = float(a) / float(b)
                clear()
                display.insert(tk.END, result)
    except ValueError:
        clear()
        display.insert(tk.END, "Error")        

buttons_frame= tk.Frame(window,bg="#ed94e5")
buttons_frame.pack(pady=10)

button7 = tk.Button(
    buttons_frame,
    text="7",
    font=("Arial", 20),
    width=4,
    height=2,
    command=lambda:click("7")
)

button7.grid(row=0, column=0, padx=5, pady=5)

button8 = tk.Button(
    buttons_frame,
    text="8",
    font=("Arial", 20),
    width=4,
    height=2,
    command=lambda:click("8")
)

button8.grid(row=0, column=1, padx=5, pady=5)

button9 = tk.Button(
    buttons_frame,
    text="9",
    font=("Arial", 20),
    width=4,
    height=2,
    command=lambda:click("9")
)

button9.grid(row=0, column=2, padx=5, pady=5)

button_divide = tk.Button(
    buttons_frame,
    text="÷",
    font=("Arial", 20),
    width=4,
    height=2,
    command=lambda:click("÷")
)

button_divide.grid(row=0, column=3, padx=5, pady=5)

button4 = tk.Button(
    buttons_frame,
    text="4",
    font=("Arial",20),
    width=4,
    height=2,
    command=lambda:click("4")
)
button4.grid(row=1,column=0, padx=5, pady=5)

button5 = tk.Button(
    buttons_frame,
    text="5",
    font=("Arial",20),
    width=4,
    height=2,
    command=lambda:click("5")
)
button5.grid(row=1,column=1, padx=5, pady=5)

button6 = tk.Button(
    buttons_frame,
    text="6",
    font=("Arial",20),
    width=4,
    height=2,
    command=lambda:click("6")
)
button6.grid(row=1,column=2, padx=5, pady=5)

button_multiply = tk.Button(
    buttons_frame,
    text="×",
    font=("Arial",20),
    width=4,
    height=2,
    command=lambda:click("×")
)
button_multiply.grid(row=1,column=3, padx=5, pady=5)

button1 = tk.Button(
    buttons_frame,
    text="1",
    font=("Arial",20),
    width=4,
    height=2,
    command=lambda:click("1")
)
button1.grid(row=2,column=0, padx=5, pady=5)

button2 = tk.Button(
    buttons_frame,
    text="2",
    font=("Arial",20),
    width=4,
    height=2,
    command=lambda:click("2")
)
button2.grid(row=2,column=1, padx=5, pady=5)

button3 = tk.Button(
    buttons_frame,
    text="3",
    font=("Arial",20),
    width=4,
    height=2,
    command=lambda:click("3")
)
button3.grid(row=2,column=2, padx=5, pady=5)

button_subtract = tk.Button(
    buttons_frame,
    text="-",
    font=("Arial",20),
    width=4,
    height=2,
    command=lambda:click("-")
)
button_subtract.grid(row=2,column=3, padx=5, pady=5)

button_clear = tk.Button(
    buttons_frame,
    text="C",
    font=("Arial", 20),
    width=4,
    height=2,
    bg="#ca66c2",
    command=clear
)

button_clear.grid(row=3, column=0, padx=5, pady=5)

button_equal = tk.Button(
    buttons_frame,
    text="=",
    font=("Arial", 20),
    width=4,
    height=2,
      bg="#ca66c2",
      
      command=calculate
)

button_equal.grid(row=3, column=2, padx=5, pady=5)

button0 = tk.Button(
    buttons_frame,
    text="0",
    font=("Arial", 20),
  command=lambda:click("0"),
    width=4,
    height=2
)

button0.grid(row=3, column=1, padx=5, pady=5)

button_add = tk.Button(
    buttons_frame,
    text="+",
    font=("Arial", 20),
    width=4,
    height=2,
    command=lambda:click("+")
)

button_add.grid(row=3, column=3, padx=5, pady=5)
window.mainloop()
