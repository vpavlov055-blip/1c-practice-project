import tkinter as tk
from tkinter import messagebox, ttk
import sqlite3
import exp

class ProjectAppV2:
    def __init__(self, root):
        self.root = root
        self.root.title("Система управления проектами - 2")
        self.root.geometry("600x450")
        self.show_login_frame()

    def show_login_frame(self):
        self.clear_frame()
        self.root.geometry("400x300")
        tk.Label(self.root, text="Вход в систему V2", font=("Arial", 16, "bold")).pack(pady=20)
        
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
            self.show_main_frame(result[0])
        else:
            messagebox.showerror("Ошибка", "Неверный логин или пароль!")

    def show_main_frame(self, role):
        self.clear_frame()
        self.root.geometry("600x500")
        
        tk.Label(self.root, text=f"Рабочая область: {role}", font=("Arial", 14, "bold")).pack(pady=10)
        tk.Label(self.root, text="Список проектов в системе:").pack(anchor="w", padx=20)
        
        columns = ("id", "name", "rate", "hours")
        self.tree = ttk.Treeview(self.root, columns=columns, show="headings", height=4)
        self.tree.heading("id", text="ID")
        self.tree.heading("name", text="Название проекта")
        self.tree.heading("rate", text="Ставка (руб/ч)")
        self.tree.heading("hours", text="План. часы")
        
        self.tree.column("id", width=40)
        self.tree.column("name", width=250)
        self.tree.column("rate", width=100)
        self.tree.column("hours", width=100)
        self.tree.pack(pady=5, fill="x", padx=20)
        
        self.load_projects()
        
        ttk.Separator(self.root, orient="horizontal").pack(fill="x", pady=10, padx=20)
        tk.Label(self.root, text="Вычислительный модуль аналитики", font=("Arial", 11, "bold")).pack()
        
        frame_calc = tk.Frame(self.root)
        frame_calc.pack(pady=5)
        
        tk.Label(frame_calc, text="Всего задач:").grid(row=0, column=0, padx=5)
        self.ent_total_tasks = tk.Entry(frame_calc, width=8)
        self.ent_total_tasks.insert(0, "10")
        self.ent_total_tasks.grid(row=0, column=1, padx=5)
        
        tk.Label(frame_calc, text="Выполнено задач:").grid(row=0, column=2, padx=5)
        self.ent_done_tasks = tk.Entry(frame_calc, width=8)
        self.ent_done_tasks.insert(0, "4")
        self.ent_done_tasks.grid(row=0, column=3, padx=5)
        
        tk.Button(self.root, text="Рассчитать метрики проекта", command=self.calculate_metrics).pack(pady=10)
        
        self.lbl_metrics_res = tk.Label(self.root, text="Процент выполнения: 0%\nСтатус проекта: Не начат", font=("Arial", 11, "italic"), fg="blue")
        self.lbl_metrics_res.pack(pady=5)

    def load_projects(self):
        conn = sqlite3.connect('projects.db')
        cursor = conn.cursor()
        cursor.execute("SELECT * FROM projects")
        for row in cursor.fetchall():
            self.tree.insert("", "end", values=row)
        conn.close()

    def calculate_metrics(self):
        try:
            total = int(self.ent_total_tasks.get())
            done = int(self.ent_done_tasks.get())
            
            if total <= 0:
                raise ArithmeticError
                
            percentage = (done / total) * 100
            
            if percentage == 100:
                status = "Завершен полностью"
            elif percentage >= 50:
                status = "Активная фаза разработки"
            elif percentage > 0:
                status = "Старт проекта / Инициация"
            else:
                status = "Разработка не начиналась"
                
            self.lbl_metrics_res.config(text=f"Процент выполнения: {percentage:.1f}%\nСтатус проекта: {status}")
        except (ValueError, ArithmeticError):
            messagebox.showerror("Ошибка", "Введите корректные числа задач (Всего задач должно быть больше 0)!")

    def clear_frame(self):
        for widget in self.root.winfo_children():
            widget.destroy()

if __name__ == "__main__":
    exp.init_database()
    root = tk.Tk()
    app = ProjectAppV2(root)
    root.mainloop()
