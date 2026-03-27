# Word Counter 📄

A command-line Python program that reads a text file and counts the total number of words in it.

Built as part of my **Codveda Technology** Python Development Internship — Level 1, Task 3.

---

## 🚀 Features

- Accepts any filename as input from the user
- Automatically appends `.txt` extension — no need to type it
- Reads the file content and counts all words
- Handles missing files with a friendly error message
- Catches unexpected errors gracefully

---

## 📸 Demo

```
Enter file name: myfile
Number of words in the file: 42
```

```
Enter file name: wrongfile
File not found. Please check the file name and try again.
```

---

## 🛠 Tech Stack

- Python 3.x
- No external libraries required

---

## ⚙️ How to Run

1. Clone the repository:
```bash
git clone https://github.com/benedictkendima/word-counter-python.git
```

2. Navigate into the project folder:
```bash
cd word-counter-python
```

3. Create a sample text file to test with:
```bash
echo "Hello world this is a test file" > myfile.txt
```

4. Run the script:
```bash
python word_counter.py
```

5. Enter the filename when prompted (without `.txt`):
```
Enter file name: myfile
Number of words in the file: 7
```

---

## 🧠 Concepts Covered

- File handling with `open()` and `with` statement
- Reading file content with `.read()`
- Splitting strings into words with `.split()`
- Counting items with `len()`
- Exception handling with `try/except`
- Catching specific errors (`FileNotFoundError`)
- Catching general errors with `Exception as e`
- f-strings for formatted output

---

## 👨‍💻 Author

**Benedict Kendima**
- GitHub: [@benedictkendima](https://github.com/benedictkendima)
- LinkedIn: [benedict-kendima-882b09300](https://linkedin.com/in/benedict-kendima-882b09300)

---

## 📜 License

This project is open source and available under the [MIT License](LICENSE).