import sqlite3

DB_NAME = "cars.db"


def create_table():
    with sqlite3.connect(DB_NAME) as conn:
        cursor = conn.cursor()
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS cars (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                make TEXT NOT NULL,
                model TEXT NOT NULL,
                type TEXT,
                year INTEGER,
                is_owned INTEGER DEFAULT 0,
                rating INTEGER
            )
        """)
        conn.commit()


def add_car(make, model, type=None, year=None):
    with sqlite3.connect(DB_NAME) as conn:
        cursor = conn.cursor()
        cursor.execute(
            "INSERT INTO cars (make, model, type, year) VALUES (?, ?, ?, ?)",
            (make, model, type, year),
        )
        conn.commit()


def get_all_cars():
    with sqlite3.connect(DB_NAME) as conn:
        cursor = conn.cursor()
        cursor.execute("SELECT * FROM cars ORDER BY id DESC")
        return cursor.fetchall()


def get_car_by_id(car_id):
    with sqlite3.connect(DB_NAME) as conn:
        cursor = conn.cursor()
        cursor.execute("SELECT * FROM cars WHERE id = ?", (car_id,))
        return cursor.fetchone()


def get_wishlist_cars():
    with sqlite3.connect(DB_NAME) as conn:
        cursor = conn.cursor()
        cursor.execute("SELECT * FROM cars WHERE is_owned = 0 ORDER BY make ASC")
        return cursor.fetchall()


def search_by_make(make_name):
    with sqlite3.connect(DB_NAME) as conn:
        cursor = conn.cursor()
        cursor.execute("SELECT * FROM cars WHERE make LIKE ?", (f"%{make_name}%",))
        return cursor.fetchall()


def mark_as_owned(car_id, rating):
    with sqlite3.connect(DB_NAME) as conn:
        cursor = conn.cursor()
        cursor.execute(
            "UPDATE cars SET is_owned = 1, rating = ? WHERE id = ?",
            (rating, car_id),
        )
        conn.commit()


def delete_car(car_id):
    with sqlite3.connect(DB_NAME) as conn:
        cursor = conn.cursor()
        cursor.execute("DELETE FROM cars WHERE id = ?", (car_id,))
        conn.commit()


if __name__ == "__main__":
    create_table()

    add_car("Toyota", "Corolla", "Sedan", 2022)
    add_car("Tesla", "Model 3", "Electric", 2023)
    add_car("Ford", "Mustang", "Coupe", 1969)
    add_car("Honda", "Civic", "Hatchback", 2021)

    all_cars = get_all_cars()
    if len(all_cars) >= 2:
        mark_as_owned(all_cars[0][0], 5)
        mark_as_owned(all_cars[2][0], 4)

    print("\n--- All cars ---")
    for car in get_all_cars():
        print(car)

    print("\n--- Wishlist cars ---")
    for car in get_wishlist_cars():
        print(car)

    print("\n--- Search make 'ford' ---")
    for car in search_by_make("ford"):
        print(car)

    print("\n--- Car with id=1 ---")
    print(get_car_by_id(1))