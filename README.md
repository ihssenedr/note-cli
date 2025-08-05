# BookNote CLI

📚 A command-line tool for taking notes while reading books.

## Features

- Add new books to your library
- Take structured notes with quotes and insights
- Quick notes for fast thoughts
- List all your books
- View all notes for a specific book
- Tag your notes for better organization

## Installation

1. Clone the repository:
```bash
git clone https://github.com/yourusername/note-cli.git
cd note-cli
```

2. Create a virtual environment:
```bash
python3 -m venv note
source note/bin/activate
```

3. Install dependencies:
```bash
pip install -r requirements.txt
```

4. Set up the database configuration:
```bash
cp config.ini.example config.ini
# Edit config.ini with your PostgreSQL database credentials
```

5. Make the CLI executable:
```bash
chmod +x booknote
sudo ln -sf $(pwd)/booknote /usr/local/bin/booknote
```

## Usage

### Add a new book
```bash
booknote new "Deep Work" --author "Cal Newport"
```

### Add a structured note
```bash
booknote note "Deep Work" "Concentration is like a muscle" "Need to train focus regularly" --chapter "Chapter 1" --tags "focus,productivity"
```

### Add a quick note
```bash
booknote quick "Deep Work" "Really interesting point about digital minimalism" --tags "minimalism"
```

### List all books
```bash
booknote list
```

### Show notes for a book
```bash
booknote show "Deep Work"
```

## Requirements

- Python 3.12+
- PostgreSQL database
- psycopg2-binary

## Configuration

Create a `config.ini` file (copy from `config.ini.example`) with your database settings:

```ini
[database]
dbname = your_database_name
user = your_username
password = your_password
host = localhost
port = 5432
```

## Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Submit a pull request

## License

MIT License
