import psycopg2
from psycopg2.extras import RealDictCursor
import configparser
import os

def get_connection():
    # Load configuration
    config = configparser.ConfigParser()
    config_path = os.path.join(os.path.dirname(os.path.dirname(__file__)), 'config.ini')
    config.read(config_path)
    
    return psycopg2.connect(
        dbname=config.get('database', 'dbname'),
        user=config.get('database', 'user'),
        password=config.get('database', 'password'),
        host=config.get('database', 'host'),
        port=config.get('database', 'port')
    )

def init_db():
    conn = get_connection()
    cur = conn.cursor()
    cur.execute("""
    CREATE TABLE IF NOT EXISTS books (
        id SERIAL PRIMARY KEY,
        title TEXT UNIQUE NOT NULL,
        author TEXT
    );
    CREATE TABLE IF NOT EXISTS notes (
        id SERIAL PRIMARY KEY,
        book_id INTEGER REFERENCES books(id),
        chapter TEXT,
        quote TEXT,
        insight TEXT,
        tags TEXT
    );
    """)
    conn.commit()
    cur.close()
    conn.close()

def create_book(title, author):
    conn = get_connection()
    cur = conn.cursor()
    try:
        cur.execute("INSERT INTO books (title, author) VALUES (%s, %s)", (title, author))
        conn.commit()
        print(f"✅ Book '{title}' created.")
    except psycopg2.errors.UniqueViolation:
        print(f"⚠️ Book '{title}' already exists.")
        conn.rollback()
    finally:
        cur.close()
        conn.close()

def add_note(book_title, chapter, quote, insight, tags):
    conn = get_connection()
    cur = conn.cursor(cursor_factory=RealDictCursor)
    cur.execute("SELECT id FROM books WHERE title = %s", (book_title,))
    book = cur.fetchone()
    if not book:
        print(f"❌ Book '{book_title}' not found.")
        return
    cur.execute(
        "INSERT INTO notes (book_id, chapter, quote, insight, tags) VALUES (%s, %s, %s, %s, %s)",
        (book['id'], chapter, quote, insight, tags)
    )
    conn.commit()
    print("📝 Note added.")
    cur.close()
    conn.close()

def list_books():
    conn = get_connection()
    cur = conn.cursor()
    cur.execute("SELECT title, author FROM books")
    books = cur.fetchall()
    print("📚 Books:")
    for title, author in books:
        print(f" - {title} by {author}")
    cur.close()
    conn.close()

def show_book(title):
    conn = get_connection()
    cur = conn.cursor(cursor_factory=RealDictCursor)
    cur.execute("SELECT id FROM books WHERE title = %s", (title,))
    book = cur.fetchone()
    if not book:
        print(f"❌ Book '{title}' not found.")
        return
    cur.execute("SELECT chapter, quote, insight, tags FROM notes WHERE book_id = %s", (book['id'],))
    notes = cur.fetchall()
    print(f"📖 Notes for '{title}':")
    for note in notes:
        print(f"--- Chapter: {note['chapter']} ---")
        print(f"> {note['quote']}")
        print(f"Insight: {note['insight']}")
        print(f"Tags: {note['tags']}\n")
    cur.close()
    conn.close()
