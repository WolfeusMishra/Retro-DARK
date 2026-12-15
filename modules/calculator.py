#!/usr/bin/env python
# coding: utf-8

# In[5]:


import tkinter as tk
from .calculator_math import calculate

class CalculatorApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Scientific Calculator")
        self.root.geometry("996x664")

        # Set the background color to black
        self.root.configure(bg="black")

        self.create_buttons()

        self.entry = tk.Entry(root, width=52, borderwidth=5, font=("Helvetica", 20), bg="black", fg="white")
        self.entry.grid(row=1, column=0, columnspan=6, padx=10, pady=10)
        self.entry.focus_set()

        DARK_label = tk.Label(root, text="DARK Calculate", font=("Helvetica", 30, "bold"), bg="black", fg="white")
        DARK_label.place(relx=0.5, rely=0.95, anchor="center")

    def create_buttons(self):
        button_texts = [
            ('7', 2, 0), ('8', 2, 1), ('9', 2, 2), ('/', 2, 3), ('C', 2, 4), ('AC', 2, 5),
            ('4', 3, 0), ('5', 3, 1), ('6', 3, 2), ('*', 3, 3), ('(', 3, 4), (')', 3, 5),
            ('1', 4, 0), ('2', 4, 1), ('3', 4, 2), ('-', 4, 3), ('sqrt', 4, 4), ('exp', 4, 5),
            ('0', 5, 0), ('.', 5, 1), ('=', 5, 2), ('+', 5, 3), ('sin', 5, 4), ('cos', 5, 5),
        ]

        for text, row, col in button_texts:
            button = tk.Button(self.root, text=text, width=10, height=2, font=("Helvetica", 15), bg="black", fg="white", command=lambda t=text: self.on_button_click(t))
            button.grid(row=row, column=col, padx=5, pady=5)

    def on_button_click(self, value):
        if value == 'C':
            current_text = self.entry.get()[:-1]
            self.entry.delete(0, tk.END)
            self.entry.insert(0, current_text)
        elif value == 'AC':
            self.entry.delete(0, tk.END)
        elif value == '=':
            try:

                result = calculate(self.entry.get())
                self.entry.delete(0, tk.END)
                self.entry.insert(0, str(result))
            except Exception:
                self.entry.delete(0, tk.END)
                self.entry.insert(0, "Error")
        else:
            current_text = self.entry.get()
            self.entry.delete(0, tk.END)
            self.entry.insert(0, current_text + value)

if __name__ == "__main__":
    root = tk.Tk()
    app = CalculatorApp(root)
    root.mainloop()


# In[ ]:


