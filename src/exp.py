import sqlite3

def init_database():
    conn = sqlite3.connect('projects.db')
    cursor = conn.cursor()
    
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS users (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            username TEXT UNIQUE NOT NULL,
            password TEXT NOT NULL,
            role TEXT NOT NULL
        )
    ''')
    
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS projects (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            hourly_rate REAL NOT NULL,
            estimated_hours REAL NOT NULL
        )
    ''')
    
    try:
        cursor.executemany("INSERT INTO users (username, password, role) VALUES (?, ?, ?)", [
            ('123', '123', 'Менеджер'),
            ('234', '234', 'Разработчик')
        ])
        cursor.execute("INSERT INTO projects (name, hourly_rate, estimated_hours) VALUES (?, ?, ?)", 
                       ('Система управления проектами', 1500.0, 120.0))
        conn.commit()
    except sqlite3.IntegrityError:
        pass
    finally:
        conn.close()

def run_computational_experiment(rate, hours):
    total_cost = rate * hours
    return total_cost

if __name__ == "__main__":
    init_database()
    result = run_computational_experiment(1500, 120)
    print(f"Расчет стоимости проекта: {result} руб.")
