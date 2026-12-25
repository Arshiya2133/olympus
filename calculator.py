import tkinter as tk

window = tk.Tk()
window.configure(bg='#100D0E')
window.geometry("300x350")
window.title("Calculator")

for i in range(4):
    window.grid_columnconfigure(i, weight=1)

for i in range(5):
    window.grid_rowconfigure(i, weight=1)


enter = tk.Entry(window, width=20, font=('Arial', 10))
enter.grid(row=0, column=0, columnspan=3, sticky='nsew')
enter.configure(bg='#1B1517',fg='#E8DDE0',insertbackground='white',bd=0)
btn1 = tk.Button(window, text='1',bg='#252525')
btn1.grid(row=1, column=0, sticky='nsew', padx=2, pady=2)
btn1.configure(
    bg='#292326',
    fg='#E8DDE0',
    activebackground='#47151D',
    activeforeground='white',
    bd=0
)

btn2 = tk.Button(window, text='2',bg='#252525')
btn2.grid(row=1, column=1, sticky='nsew', padx=2, pady=2)
btn2.configure(
    bg='#292326',
    fg='#E8DDE0',
    activebackground='#47151D',
    activeforeground='white',
    bd=0
)
btn3 = tk.Button(window, text='3',bg='#252525')
btn3.grid(row=1, column=2, sticky='nsew', padx=2, pady=2)
btn3.configure(
    bg='#292326',
    fg='#E8DDE0',
    activebackground='#47151D',
    activeforeground='white',
    bd=0
)
btn4 = tk.Button(window, text='4',bg='#252525')
btn4.grid(row=2, column=0, sticky='nsew', padx=2, pady=2)
btn4.configure(
    bg='#292326',
    fg='#E8DDE0',
    activebackground='#47151D',
    activeforeground='white',
    bd=0
)
btn5 = tk.Button(window, text='5',bg='#252525')
btn5.grid(row=2, column=1, sticky='nsew', padx=2, pady=2)
btn5.configure(
    bg='#292326',
    fg='#E8DDE0',
    activebackground='#47151D',
    activeforeground='white',
    bd=0
)
btn6 = tk.Button(window, text='6',bg='#252525')
btn6.grid(row=2, column=2, sticky='nsew', padx=2, pady=2)
btn6.configure(
    bg='#292326',
    fg='#E8DDE0',
    activebackground='#47151D',
    activeforeground='white',
    bd=0
)
btn7 = tk.Button(window, text='7',bg='#252525')
btn7.grid(row=3, column=0, sticky='nsew', padx=2, pady=2)
btn7.configure(
    bg='#292326',
    fg='#E8DDE0',
    activebackground='#47151D',
    activeforeground='white',
    bd=0
)
btn8 = tk.Button(window, text='8',bg='#252525')
btn8.grid(row=3, column=1, sticky='nsew', padx=2, pady=2)
btn8.configure(
    bg='#292326',
    fg='#E8DDE0',
    activebackground='#47151D',
    activeforeground='white',
    bd=0
)
btn9 = tk.Button(window, text='9',bg='#252525')
btn9.grid(row=3, column=2, sticky='nsew', padx=2, pady=2)
btn9.configure(
    bg='#292326',
    fg='#E8DDE0',
    activebackground='#47151D',
    activeforeground='white',
    bd=0
)
btn0 = tk.Button(window, text='0',bg='#252525')
btn0.grid(row=4, column=1, sticky='nsew', padx=2, pady=2)
btn0.configure(
    bg='#292326',
    fg='#E8DDE0',
    activebackground='#47151D',
    activeforeground='white',
    bd=0
)
equals=tk.Button(window,text='=')
equals.grid(row=4,column=2,sticky='nsew',padx=2,pady=2)
equals.configure(
    bg='#C52B40',
    fg='white',
    activebackground='#8F1D2C',
    activeforeground='white',
    bd=0
)
clear=tk.Button(window,text='c')
clear.grid(row=4,column=0,sticky='nsew',padx=2,pady=2)
clear.configure(
    bg='#C52B40',
    fg='white',
    activebackground='#8F1D2C',
    activeforeground='white',
    bd=0
)
plus=tk.Button(window,text='+')
plus.grid(row=1,column=3,sticky='nsew',padx=2,pady=2)
window.mainloop()