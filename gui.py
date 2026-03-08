import ttkbootstrap as ttk
import pyperclip
from ttkbootstrap.constants import *
from generator import gen_password
from config import TITLE, THEME, SIZE


class PasswordGen:
    def __init__(self):
        self.app = ttk.Window(title=TITLE, themename=THEME)
        self.app.geometry(SIZE)
        self.curr_pass = ''
        self.build_ui()

    def build_ui(self):
        self.lab1 = ttk.Label(self.app, text="██▓▒░⡷⠂𝚆𝚒𝚝𝚊𝚓 𝚠 𝚐𝚎𝚗𝚎𝚛𝚊𝚝𝚘𝚛𝚣𝚎 𝚑𝚊𝚜𝚎ł!⠐⢾░▒▓██", font=("Arial", 20))
        self.lab1.pack(pady=20)

        self.lab2 = ttk.Label(self.app, text="Wpisz poniżej jak długie ma być hasło", font=("Consolas", 16))
        self.lab2.pack(pady=40)

        self.pass_len = ttk.Entry(self.app, width=5)
        self.pass_len.pack(pady=10)

        self.btn_gen = ttk.Button(self.app, text="Generuj hasło", command=self.generate, bootstyle="success")
        self.btn_gen.pack(pady=10)

        self.btn_copy = ttk.Button(self.app, text="📋", command=self.copy_pass, bootstyle="primary")

        self.lab_pass = ttk.Label(self.app, text="Twoje hasło to:", font=("Consolas", 16))

        self.lab_pass_val = ttk.Entry(self.app, font=("Arial", 20, "bold"), width=30)

        self.lab_copy = ttk.Label(self.app, text="", font=("Arial", 10))

    def generate(self):
        try:
            length = int(self.pass_len.get())
            if length <= 0:
                raise ValueError
        except ValueError:
            self.lab_pass.configure(text="Długość hasła musi być liczbą dodatnią!", bootstyle="danger")
            self.lab_pass.pack(pady=20)
            return

        password = gen_password(length)
        self.curr_pass = password

        self.lab_pass.configure(text="Twoje hasło to:")
        self.lab_pass.pack(pady=(30, 5))

        self.lab_pass_val.config(state="normal")
        self.lab_pass_val.delete(0, END)
        self.lab_pass_val.insert(0, password)
        self.lab_pass_val.config(state="readonly")
        self.lab_pass_val.pack(pady=(10, 5))

        self.btn_copy.pack(pady=(30, 10))

    def copy_pass(self):
        pyperclip.copy(self.curr_pass)
        self.lab_copy.configure(text="Skopiowano do schowka", bootstyle="success")
        self.lab_copy.pack()
        self.lab_copy.after(2000, lambda: self.lab_copy.configure(text=""))

    def run(self):
        self.app.mainloop()
