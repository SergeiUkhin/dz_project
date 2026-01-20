import psycopg

# Дані для підключення (змініть на свої, якщо відрізняються)
connection_params = {
    "host": "localhost",
    "user": "postgres",
    "password": "postgres",  # Введіть ваш пароль тут
    "port": "5432"
}

# КРОК 1: Підключення до стандартної бази postgres для створення нової БД
try:
    with psycopg.connect(**connection_params, autocommit=True) as conn:
        with conn.cursor() as cur:
            # Видаляємо БД, якщо вона існує (для тестів), і створюємо нову
            cur.execute("DROP DATABASE IF EXISTS online_cinema")
            cur.execute("CREATE DATABASE online_cinema WITH ENCODING = 'UTF8'")
            print("База даних 'online_cinema' успішно створена.")
except Exception as e:
    print(f"Помилка при створенні БД: {e}")

# КРОК 2: Підключення до створеної бази 'online_cinema'
cinema_params = connection_params.copy()
cinema_params["dbname"] = "online_cinema"

try:
    with psycopg.connect(**cinema_params) as conn:
        with conn.cursor() as cur:
            # Створення таблиці фільмів
            cur.execute("""
                CREATE TABLE IF NOT EXISTS movies (
                    movie_id SERIAL PRIMARY KEY,
                    title VARCHAR(255) NOT NULL,
                    release_year INT,
                    rating NUMERIC(3, 1),
                    genre VARCHAR(100) NOT NULL
                )
            """)

            # Заповнення таблиці записами
            movies_data = [
                ("Інтерстеллар", 2014, 8.7, "Наукова фантастика"),
                ("Початок", 2010, 8.8, "Бойовик"),
                ("Дюна", 2021, 8.0, "Пригоди")
            ]

            # Використовуємо executemany для ефективної вставки
            cur.executemany(
                "INSERT INTO movies (title, release_year, rating, genre) VALUES (%s, %s, %s, %s)",
                movies_data
            )

            # Зберігаємо зміни (commit виконується автоматично при виході з блоку with conn)
            print("Таблиця створена та заповнена даними.")

except Exception as e:
    print(f"Помилка при роботі з таблицями: {e}")