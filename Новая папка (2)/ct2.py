import sqlite3


class Animal:
    def __init__(self, name: str, age: int):
        self.name = name
        self.age = age

    def info(self) -> str:
        return f"Animal: {self.name}, age {self.age}"


class Dog(Animal):
    def __init__(self, name: str, age: int, breed: str):
        super().__init__(name, age)
        self.breed = breed

    def info(self) -> str:
        return f"Dog: {self.name}, age {self.age}, breed {self.breed}"


class Employee:
    def __init__(self, name: str, salary: float):
        self.name = name
        self.salary = salary

    def work(self) -> str:
        return f"Employee {self.name} works for ${self.salary:.2f}"


class Programmer(Employee):
    def __init__(self, name: str, salary: float, language: str):
        super().__init__(name, salary)
        self.language = language

    def code(self) -> str:
        return f"Programmer {self.name} codes in {self.language}"


class Transport:
    def __init__(self, brand: str, speed: float):
        self.brand = brand
        self.speed = speed

    def show_info(self) -> str:
        return f"Transport {self.brand}, speed {self.speed} km/h"


class Car(Transport):
    def __init__(self, brand: str, speed: float, doors: int):
        super().__init__(brand, speed)
        self.doors = doors

    def show_info(self) -> str:
        return f"Car {self.brand}, speed {self.speed} km/h, doors {self.doors}"


class Bike(Transport):
    def __init__(self, brand: str, speed: float, bike_type: str):
        super().__init__(brand, speed)
        self.bike_type = bike_type

    def show_info(self) -> str:
        return f"Bike {self.brand}, speed {self.speed} km/h, type {self.bike_type}"


def create_table(connection: sqlite3.Connection, create_sql: str) -> None:
    cursor = connection.cursor()
    cursor.execute(create_sql)
    connection.commit()


def insert_row(connection: sqlite3.Connection, insert_sql: str, values: tuple) -> None:
    cursor = connection.cursor()
    cursor.execute(insert_sql, values)
    connection.commit()


def fetch_all(connection: sqlite3.Connection, select_sql: str) -> list[tuple]:
    cursor = connection.cursor()
    cursor.execute(select_sql)
    return cursor.fetchall()


def setup_animals_db() -> None:
    connection = sqlite3.connect("animals.db")
    create_table(
        connection,
        """
        CREATE TABLE IF NOT EXISTS dogs (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            age INTEGER NOT NULL,
            breed TEXT NOT NULL
        )
        """,
    )

    dog = Dog(name="Buddy", age=4, breed="Golden Retriever")
    insert_row(
        connection,
        "INSERT INTO dogs (name, age, breed) VALUES (?, ?, ?)",
        (dog.name, dog.age, dog.breed),
    )

    print("Dogs table records:")
    for row in fetch_all(connection, "SELECT id, name, age, breed FROM dogs"):
        print(row)
    connection.close()


def setup_employees_db() -> None:
    connection = sqlite3.connect("employees.db")
    create_table(
        connection,
        """
        CREATE TABLE IF NOT EXISTS programmers (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            salary REAL NOT NULL,
            language TEXT NOT NULL
        )
        """,
    )

    programmer = Programmer(name="Alex", salary=85000.0, language="Python")
    insert_row(
        connection,
        "INSERT INTO programmers (name, salary, language) VALUES (?, ?, ?)",
        (programmer.name, programmer.salary, programmer.language),
    )

    print("Programmers table records:")
    for row in fetch_all(connection, "SELECT id, name, salary, language FROM programmers"):
        print(row)
    connection.close()


def setup_transport_db() -> None:
    connection = sqlite3.connect("transport.db")
    create_table(
        connection,
        """
        CREATE TABLE IF NOT EXISTS vehicles (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            brand TEXT NOT NULL,
            speed REAL NOT NULL,
            type TEXT NOT NULL,
            extra_info TEXT NOT NULL
        )
        """,
    )

    car = Car(brand="Toyota", speed=180.0, doors=4)
    bike = Bike(brand="Trek", speed=35.0, bike_type="Mountain")

    insert_row(
        connection,
        "INSERT INTO vehicles (brand, speed, type, extra_info) VALUES (?, ?, ?, ?)",
        (car.brand, car.speed, "Car", f"doors={car.doors}"),
    )
    insert_row(
        connection,
        "INSERT INTO vehicles (brand, speed, type, extra_info) VALUES (?, ?, ?, ?)",
        (bike.brand, bike.speed, "Bike", f"bike_type={bike.bike_type}"),
    )

    print("Vehicles table records:")
    for row in fetch_all(connection, "SELECT id, brand, speed, type, extra_info FROM vehicles"):
        print(row)
    connection.close()


if __name__ == "__main__":
    setup_animals_db()
    print()
    setup_employees_db()
    print()
    setup_transport_db()
