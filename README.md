# Library Management System

## Overview
This is a simple Library Management System developed in Python using Object-Oriented Programming (OOP).

The system allows:
- Adding books
- Removing books
- Searching books
- Registering members
- Borrowing books
- Returning books
- Viewing statistics
- Saving and loading data using JSON files

## Project Structure

week5-library-system/
│
├── library_system/
│   ├── __init__.py
│   ├── book.py
│   ├── member.py
│   ├── library.py
│   └── main.py
│
└── data/
    ├── books.json
    └── members.json

## Features

### Book Management
- Add books
- Remove books
- Display all books
- Search books by title, author, or ISBN

### Member Management
- Add members
- Display members

### Borrow and Return
- Borrow available books
- Return borrowed books

### Data Persistence
- Save books and members to JSON files
- Load saved data automatically

### Statistics
- Total books
- Available books
- Borrowed books
- Total members

## How to Run

1. Open terminal.
2. Navigate to the project folder.

```bash
cd library_system
python main.py
