import sqlite3


def main():
    # Ma'lumotlar bazasiga ulanish (kutubxona.db fayli avtomatik yaratiladi)
    conn = sqlite3.connect("kutubxona.db")
    cursor = conn.cursor()

    # Qayta ishga tushirganda xatolik bo'lmasligi uchun eski jadvallarni tozalash
    cursor.execute("DROP TABLE IF EXISTS books;")
    cursor.execute("DROP TABLE IF EXISTS authors;")

    # 1. books jadvalini yaratish
    cursor.execute("""
        CREATE TABLE books (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            title VARCHAR(100),
            author VARCHAR(50),
            year INT,
            category VARCHAR(30)
        );
    """)

    # 2. Kamida 5 ta kitob qo'shish
    books_data = [
        ("O‘tkan kunlar", "Abdulla Qodiriy", 1925, "Roman"),
        ("Mehrobdan chayon", "Abdulla Qodiriy", 1929, "Roman"),
        ("Clean Code", "Robert Martin", 2008, "Dasturlash"),
        ("Yulduzli tunlar", "Pirimqul Qodirov", 1978, "Tarixiy"),
        ("Atomic Habits", "James Clear", 2018, "Psixologiya"),
        ("Grokking Algorithms", "Aditya Bhargava", 2016, "Dasturlash"),
    ]
    cursor.executemany(
        "INSERT INTO books (title, author, year, category) VALUES (?, ?, ?, ?);",
        books_data,
    )
    conn.commit()

    print("=== 2. Qo'shilgan kitoblar ===")
    for row in cursor.execute("SELECT * FROM books;"):
        print(row)

    # 3. Bitta kitobning yilini UPDATE bilan o'zgartirish
    cursor.execute("""
        UPDATE books
        SET year = 1926
        WHERE id = 1;
    """)
    conn.commit()

    print("\n=== 3. UPDATE dan keyin (id = 1) ===")
    for row in cursor.execute("SELECT * FROM books WHERE id = 1;"):
        print(row)

    # 4. Bitta kitobni DELETE bilan o'chirish
    cursor.execute("""
        DELETE FROM books
        WHERE id = 5;
    """)
    conn.commit()

    print("\n=== 4. DELETE dan keyingi barcha kitoblar (id = 5 o'chirildi) ===")
    for row in cursor.execute("SELECT * FROM books;"):
        print(row)

    # 5. Har bir category bo'yicha kitoblar sonini GROUP BY + COUNT bilan topish
    print("\n=== 5. Category bo'yicha kitoblar soni ===")
    cursor.execute("""
        SELECT category, COUNT(*) AS kitoblar_soni
        FROM books
        GROUP BY category;
    """)
    for category, count in cursor.fetchall():
        print(f"{category}: {count} ta")

    # 6. Qo'shimcha: authors jadvali yaratib, JOIN orqali kitob va muallif nomini birga chiqarish
    cursor.execute("""
        CREATE TABLE authors (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name VARCHAR(50),
            country VARCHAR(50)
        );
    """)

    authors_data = [
        ("Abdulla Qodiriy", "O‘zbekiston"),
        ("Robert Martin", "AQSH"),
        ("Pirimqul Qodirov", "O‘zbekiston"),
        ("Aditya Bhargava", "AQSH"),
    ]
    cursor.executemany(
        "INSERT INTO authors (name, country) VALUES (?, ?);",
        authors_data,
    )
    conn.commit()

    print("\n=== 6. JOIN orqali kitob va muallif ma'lumotlari ===")
    cursor.execute("""
        SELECT b.title AS kitob_nomi, a.name AS muallif, a.country AS davlat
        FROM books b
        INNER JOIN authors a ON b.author = a.name;
    """)
    for title, author, country in cursor.fetchall():
        print(f"{title} — {author} ({country})")

    conn.close()


if __name__ == "__main__":
    main()