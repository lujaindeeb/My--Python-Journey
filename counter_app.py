import tkinter as tk
window=tk.Tk()
window.title("Counter App")
window.geometry("400x400")
window.configure(bg="#280309")
title=tk.Label(
    window,
    text="Smart counter",
    font=("Arial", 25),
   
)  
title.pack(pady=20) 
counter=tk.Label(
    window,
    text="0",
    font=("Arial", 40),
    bg="#FFFFFF"
   
)  
counter.pack(pady=20)
count =0
def increase():
    global count
    count=count+1
    counter.config(text=count)
def decrease():
    global count
    count=count -1
    counter.config(text=count)
def reset():
    global count
    count=0
    counter.config(text=count)
button_increase=tk.Button(
 window ,text="+1",
  font=("Arial", 18),
  width=10,
  height=1,
  bg="#FFFFFF",
  fg="#000000",
  command=increase
 )
button_increase.pack(pady=5)

button_decremnt=tk.Button(
 window ,text="-1",
  font=("Arial", 18),
  width=10,
  height=1,
  bg="#FFFFFF",
  fg="#000000",
  command=decrease
 )
button_decremnt.pack(pady=5)

button_reset=tk.Button(
 window ,text="Reset",
  font=("Arial", 18),
  width=10,
  height=1,
  bg="#272526",
  fg="#FFFFFF",
  command=reset
 )
button_reset.pack(pady=5)


window.mainloop()