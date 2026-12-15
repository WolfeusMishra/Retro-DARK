#!/usr/bin/env python
# coding: utf-8

# In[1]:


import tkinter as tk
from .paths import set_icon, launch
from . import accounts

class AccountCreator:
    def __init__(self, root):
        self.root = root
        self.root.title("Dark Account Creator")
        self.root.geometry("500x600")
        self.root.configure(bg="black")

        # Set application icon
        set_icon(self.root)

        self.heading_label = tk.Label(root, text="DARK(c) Account", font=("Helvetica", 24, "bold"), bg="black", fg="white")
        self.heading_label.pack(pady=20)

        self.name_label = tk.Label(root, text="Name:", font=("Helvetica", 12), bg="black", fg="white")
        self.name_label.pack()

        self.name_entry = tk.Entry(root, font=("Helvetica", 12))
        self.name_entry.pack()

        self.username_label = tk.Label(root, text="Username:", font=("Helvetica", 12), bg="black", fg="white")
        self.username_label.pack()

        self.username_entry = tk.Entry(root, font=("Helvetica", 12))
        self.username_entry.pack()

        self.password_label = tk.Label(root, text="Password:", font=("Helvetica", 12), bg="black", fg="white")
        self.password_label.pack()

        self.password_entry = tk.Entry(root, show="*", font=("Helvetica", 12))
        self.password_entry.pack()

        self.submit_button = tk.Button(root, text="Create DARK Account", font=("Helvetica", 14), command=self.create_account)
        self.submit_button.pack(pady=20)

        self.status_label = tk.Label(root, text="", font=("Helvetica", 12), bg="black", fg="green")
        self.status_label.pack()

    def create_account(self):
        name = self.name_entry.get().strip()
        username = self.username_entry.get().strip()
        password = self.password_entry.get()
        if not (name and username and password):
            self.status_label.config(text="Complete all fields.")
            return
        try:
            accounts.create(name, username, password)
        except ValueError as exc:
            self.status_label.config(text=str(exc))
            return
        self.status_label.config(text="Account created successfully!")
        self.root.after(1200, self.close_window)

    def close_window(self):
        launch("login")
        self.root.destroy()

if __name__ == "__main__":
    root = tk.Tk()
    app = AccountCreator(root)
    root.mainloop()


# In[ ]:


