import argparse
from utils.db import init_db, create_book, add_note, list_books, show_book

parser = argparse.ArgumentParser(description="📚 Take notes while reading books.")
subparsers = parser.add_subparsers(dest="command")

# Add new book
new_parser = subparsers.add_parser("new")
new_parser.add_argument("title", help="Book title")
new_parser.add_argument("--author", help="Author name")

# Add note
note_parser = subparsers.add_parser("note")
note_parser.add_argument("book", help="Book title")
note_parser.add_argument("quote", help="Quote from the book")
note_parser.add_argument("insight", help="Your insight about the quote")
note_parser.add_argument("--chapter", default="", help="Chapter name (optional)")
note_parser.add_argument("--tags", default="", help="Comma-separated tags (optional)")

# Quick note (even simpler)
quick_parser = subparsers.add_parser("quick", help="Quick note with just book and text")
quick_parser.add_argument("book", help="Book title")
quick_parser.add_argument("text", help="Your note/insight")
quick_parser.add_argument("--tags", default="", help="Comma-separated tags (optional)")

# List books
subparsers.add_parser("list")

# Show book
show_parser = subparsers.add_parser("show")
show_parser.add_argument("title")

args = parser.parse_args()
init_db()

if args.command == "new":
    create_book(args.title, args.author)
elif args.command == "note":
    add_note(args.book, args.chapter, args.quote, args.insight, args.tags)
elif args.command == "quick":
    add_note(args.book, "", "", args.text, args.tags)
elif args.command == "list":
    list_books()
elif args.command == "show":
    show_book(args.title)
else:
    parser.print_help()
