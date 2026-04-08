Python CLI Tools
Contact Assistant Bot & Log Analyzer
Author: Valeriia

<p align="center">
<img src="https://img.shields.io/badge/Python-3.10+-blue.svg" />
<img src="https://img.shields.io/badge/Status-Active-success.svg" />
<img src="https://img.shields.io/badge/Type-CLI%20Tools-orange.svg" />
<img src="https://img.shields.io/badge/License-MIT-green.svg" />
</p>


<Overview>
This repository contains two independent Python command‑line utilities:

1️⃣ <Contact Assistant Bot>
Interactive CLI bot for managing a simple contact book.
Supports adding, editing, searching, and listing contacts.
All user input errors are handled via a custom decorator input_error.

2️⃣ <Log Analyzer>
A command‑line tool for parsing log files, counting log levels, and filtering entries by level.

Both projects are written in clean, structured Python.


<Project 1: Contact Assistant Bot
✨ Features
Add new contacts>

Change existing phone numbers

Show phone by name

Display all saved contacts

Graceful error handling via input_error decorator

Never crashes on invalid input

Simple and intuitive CLI interface


<Error Handling Decorator>
All command handlers use a shared decorator:

<KeyError → "Contact not found.">

<ValueError → "Give me name and phone please.">

<IndexError → "Enter user name.">

<This ensures stable, predictable behavior.>

▶️ <Usage Example>
<Enter a command:> add
Give me name and phone please
<Enter a command:> add Bob 12345
Contact added.
<Enter a command:> phone Bob
Bob: 12345
<Enter a command:> all
Bob: 12345
<Enter a command:> exit
bye


▶️ <Run the Bot>

python bot.py


<Project 2: Log Analyzer
✨ Features>
Reads log files from a given path

Optional filtering by log level

Counts occurrences of INFO / ERROR / DEBUG / WARNING

Displays results in a formatted table

Handles missing files and malformed lines


▶️ <Run the Analyzer>

Show statistics:
python log_analyzer.py logs.txt

Filter by level:
python log_analyzer.py logs.txt error

<Example Output>

Level      | Counts
INFO       | 12
ERROR      | 3
DEBUG      | 5
WARNING    | 2



🛠️ <Technologies Used>
Python 3

Decorators

Exception handling

CLI interaction

File parsing

Functional programming (filter, list comprehensions)


🤝 <Contributing>
Pull requests are welcome!
If you want to propose improvements, feel free to open an issue.