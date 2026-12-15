#!/usr/bin/env python
# coding: utf-8

# In[20]:


import tkinter as tk
from .paths import set_icon, launch
from . import accounts

class LoginApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Login Page")
        self.root.geometry("300x500")
        self.root.configure(bg="black")  # Set the background color to black

        # Set application icon
        set_icon(self.root)

        self.heading_label = tk.Label(root, text="DARK(c) Login Page", font=("Helvetica", 16, "bold"), bg="black", fg="white")
        self.heading_label.pack(pady=20)

        self.username_label = tk.Label(root, text="Username:", font=("Helvetica", 12), bg="black", fg="white")
        self.username_label.pack()

        self.username_entry = tk.Entry(root, font=("Helvetica", 12))
        self.username_entry.pack()

        self.password_label = tk.Label(root, text="Password:", font=("Helvetica", 12), bg="black", fg="white")
        self.password_label.pack()

        self.password_entry = tk.Entry(root, show="*", font=("Helvetica", 12))
        self.password_entry.pack()

        self.login_button = tk.Button(root, text="Login", font=("Helvetica", 14), command=self.login)
        self.login_button.pack(pady=20)

        self.status_label = tk.Label(root, text="", font=("Helvetica", 12), bg="black", fg="green")
        self.status_label.pack()

    def login(self):
        username = self.username_entry.get().strip()
        password = self.password_entry.get()
        if username and password and accounts.verify(username, password):
            self.status_label.config(text="Login Successful")
            self.root.after(1000, self.open_home)
        else:
            self.status_label.config(text="Login Failed")

    def open_home(self):
        launch("home")
        self.root.destroy()

if __name__ == "__main__":
    root = tk.Tk()
    app = LoginApp(root)
    root.mainloop()


# In[ ]:


