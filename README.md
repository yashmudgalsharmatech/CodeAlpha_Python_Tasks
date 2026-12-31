# 🐍 CodeAlpha Python Programming Internship Tasks

This repository contains three practical, console-based Python projects built as part of my **Python Programming Internship** at **CodeAlpha**. All scripts are built using Python's built-in standard libraries without external dependencies.

---

## 📂 Projects Included

### 1. Stock Portfolio Tracker (`stock_portfolio_tracker.py`)
A command-line investment calculator that tracks stock purchases and generates an expense summary.
- **How it works:** Uses a predefined dictionary of stock prices (`AAPL`, `TSLA`, `GOOGL`, `MSFT`, `AMZN`), takes user input for stock symbols and share quantities, validates inputs against invalid symbols or non-numeric entries using `try-except`, and calculates the total portfolio value.
- **File Export:** Optionally exports the final itemized breakdown into a clean `portfolio_summary.txt` file.
- **Key Concepts Used:** Dictionaries, `while` loops, `try-except` error handling, string formatting, and file I/O (`open()`).

---

### 2. Automated JPG File Mover (`jpg_file_mover.py`)
A directory cleanup automation script designed to sort image files automatically.
- **How it works:** Scans a target folder (or automatically creates a test directory `sample_downloads` with sample files if none is provided), identifies all `.jpg` / `.jpeg` files, and moves them into a dedicated `JPG_Images` folder while leaving other file types (like `.pdf` or `.txt`) untouched.
- **Key Concepts Used:** Python `os` and `shutil` modules, directory traversal, file extension filtering, and automated folder creation.

---

### 3. Basic Rule-Based Chatbot (`basic_chatbot.py`)
An interactive terminal-based conversational bot that responds to common user greetings and queries.
- **How it works:** Cleans user text using `.lower().strip()` and routes messages through a dedicated response function (`get_bot_reply()`) using conditional logic until the user types `bye` or `exit`.
- **Key Concepts Used:** Functions, conditional statements (`if-elif-else`), string normalization, and continuous `while` loops.

---

## ⚙️ How to Run Locally

1. **Clone the repository:**
   ```bash
   git clone https://github.com
   cd CodeAlpha_Python_Tasks
   ```

2. **Run any of the scripts using Python 3:**
   ```bash
   python stock_portfolio_tracker.py
   python jpg_file_mover.py
   python basic_chatbot.py
   ```

---

## 👤 Author

**Yash Mudgal**
- **GitHub:** [@yashmudgalsharmatech](https://github.com)
- **LinkedIn:** [Yash Mudgal](https://linkedin.com)
