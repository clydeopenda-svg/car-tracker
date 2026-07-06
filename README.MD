# Car Tracker

A simple command-line project that uses Python's built-in `sqlite3` module to store and manage a personal list of cars — ones you own and ones you want.

## What it does

- Stores cars in a local SQLite database (`cars.db`)
- Lets you add cars, view all of them, filter for ones you don't own yet, search by make, mark a car as owned with a rating, and delete a car
- Uses parameterised queries (`?` placeholders) everywhere to avoid SQL injection

## Requirements

- Python 3 (no external packages, no pip install needed — `sqlite3` is built in)

## How to run it

```bash
python3 cars.py
```

This will:
1. Create `cars.db` if it doesn't already exist
2. Insert four sample cars
3. Mark two of them as owned
4. Print out all cars, the wishlist, a search result, and one car looked up by id

## Database schema

**Table: `cars`**

| Column     | Type    | Notes                              |
|------------|---------|-------------------------------------|
| id         | INTEGER | Primary key, auto-increments        |
| make       | TEXT    | e.g. "Toyota"                       |
| model      | TEXT    | e.g. "Corolla"                      |
| type       | TEXT    | e.g. "Sedan", "SUV", "Coupe"        |
| year       | INTEGER | Model year                          |
| is_owned   | INTEGER | 0 = wishlist, 1 = owned              |
| rating     | INTEGER | 1–5, only set once owned            |

## Functions

| Function                  | Purpose                                      |
|----------------------------|-----------------------------------------------|
| `create_table()`           | Creates the `cars` table if missing           |
| `add_car(make, model, type, year)` | Inserts a new car                     |
| `get_all_cars()`            | Returns every car, newest first               |
| `get_car_by_id(car_id)`     | Returns one car, or `None` if not found       |
| `get_wishlist_cars()`       | Returns cars not yet owned, sorted by make    |
| `search_by_make(make_name)` | Partial, case-insensitive search by make      |
| `mark_as_owned(car_id, rating)` | Marks a car as owned and sets its rating  |
| `delete_car(car_id)`        | Removes a car from the database               |

## Viewing the database visually

The `cars.db` file can be opened with [DB Browser for SQLite](https://sqlitebrowser.org) (free) to inspect the table and rows without writing any code.

## Notes

- Every SQL query uses `?` placeholders instead of inserting values directly into the query string, which protects against SQL injection.
- Each function opens its own connection using a `with` block, so the connection closes automatically once the function finishes.