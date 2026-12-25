# Text File Analyzer

A beginner-friendly Python project that analyzes text files and provides useful information about their content.

## Features

- Count total characters, including spaces and line breaks.
- Count total words.
- Count total lines.
- Find the most frequently used word.
- Handle uppercase and lowercase words consistently.
- Remove common punctuation from the beginning and end of words when calculating frequency.
- Handle missing files using exception handling.
- Handle empty files.

## Technologies Used

- Python
- File Handling
- Strings
- Lists
- Dictionaries
- Loops
- Exception Handling

## Project Structure

```text
text-file-analyzer/
│
├── main.py
├── sample.txt
└── README.md
```

## How to Run

**Step 1:** Clone the repository.

**Step 2:** Open the project folder in VS Code.

**Step 3:** Open the terminal in the `text-file-analyzer` directory.

**Step 4:** Run the following command:

```bash
python main.py
```

**Step 5:** Enter the name of the text file when prompted.

Example:

```text
Enter file name: sample.txt
```

## Sample Input

```text
Python is easy.
Python is interesting.
I love Python.
```

## Sample Output

```text
========== TEXT FILE ANALYZER ==========

File Name: sample.txt

Total Words: 9
Total Lines: 3
Total Characters: 53

Most Frequent Word: python
Frequency: 3

========================================
```

Note: The character count includes spaces, punctuation and line breaks. It may vary depending on the file's exact content and trailing newline.

## Error Handling

The program handles missing files using `FileNotFoundError` and displays an appropriate error message.

## Learning Objectives

This project helps Python beginners practise file handling, string methods, lists, dictionaries, loops and exception handling.