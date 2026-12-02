import tkinter as tk
from tkinter import messagebox
import sqlite3
import exp

class ProjectAppV1:
    def __init__(self, root):
        self.root = root
        self.root.title("Система управления проектами - 1")
        self.root.geometry("400x300")
        self.root.resizable(False, False)
        self.show_login_frame()

    def show_login_frame(self):
        self.clear_frame()
        tk.Label(self.root, text="Вход в систему", font=("Arial", 16, "bold")).pack(pady=20)
        
        tk.Label(self.root, text="Логин:").pack()
        self.ent_login = tk.Entry(self.root)
        self.ent_login.pack(pady=5)
        
        tk.Label(self.root, text="Пароль:").pack()
        self.ent_password = tk.Entry(self.root, show="*")
        self.ent_password.pack(pady=5)
        
        tk.Button(self.root, text="Войти", width=15, command=self.login_auth).pack(pady=20)

    def login_auth(self):
        login = self.ent_login.get()
        password = self.ent_password.get()
        
        conn = sqlite3.connect('projects.db')
        cursor = conn.cursor()
        cursor.execute("SELECT role FROM users WHERE username=? AND password=?", (login, password))
        result = cursor.fetchone()
        conn.close()
        
        if result:
            role = result[0]
            messagebox.showinfo("Успех", f"Успешный вход! Роль: {role}")
            self.show_main_frame(role)
        else:
            messagebox.showerror("Ошибка", "Неверный логин или пароль!")

    def show_main_frame(self, role):
        self.clear_frame()
        tk.Label(self.root, text=f"Панель управления: {role}", font=("Arial", 14, "bold")).pack(pady=10)
        tk.Label(self.root, text="Расчет бюджета текущего проекта", font=("Arial", 10, "italic")).pack(pady=5)
        
        tk.Label(self.root, text="Часовая ставка (руб):").pack()
        self.ent_rate = tk.Entry(self.root)
        self.ent_rate.pack()
        
        tk.Label(self.root, text="Плановые трудозатраты (часы):").pack()
        self.ent_hours = tk.Entry(self.root)
        self.ent_hours.pack()
        
        tk.Button(self.root, text="Рассчитать", command=self.calculate_cost).pack(pady=10)
        
        self.lbl_result = tk.Label(self.root, text="Итоговая стоимость: 0 руб.", font=("Arial", 11, "bold"), fg="green")
        self.lbl_result.pack(pady=5)

    def calculate_cost(self):
        try:
            rate = float(self.ent_rate.get())
            hours = float(self.ent_hours.get())
            total = exp.run_computational_experiment(rate, hours)
            self.lbl_result.config(text=f"Итоговая стоимость: {total:,.2f} руб.")
        except ValueError:
            messagebox.showerror("Ошибка ввода", "Пожалуйста, введите числовые значения!")

    def clear_frame(self):
        for widget in self.root.winfo_children():
            widget.destroy()

if __name__ == "__main__":
    exp.init_database()
    root = tk.Tk()
    app = ProjectAppV1(root)
    root.mainloop()
