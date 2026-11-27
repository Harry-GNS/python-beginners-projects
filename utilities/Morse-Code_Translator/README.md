# Morse Code Translator

A simple Python program to **encode text into Morse code** and **decode Morse code back into text**.  
This project was built as part of the `python-beginners-projects` repository.

---

## ✨ Features
- Convert English text into Morse code
- Decode Morse code back into English text
- Handles unknown characters with `?`
- Simple command-line interface

---

## 📖 Usage

1. Run the script:
   ```bash
   python morse_translator.py
   ```

---

## Sample Outputs

1. Encoding
   ```bash
    Morse Code Translator
    Type 'E' to encode text to Morse or 'D' to decode Morse to text: E
    Enter the text to encode: HELLO WORLD
    Encoded Morse:
    .... . .-.. .-.. ---   .-- --- .-. .-.. -..
   ```

---

2. Decoding
   ```bash
    Morse Code Translator
    Type 'E' to encode text to Morse or 'D' to decode Morse to text: D
    Note: Separate Morse letters with spaces and words with 3 spaces or a /.
    Enter the Morse code to decode: .... . .-.. .-.. ---   .-- --- .-. .-.. -..
    Decoded Text:
    HELLO WORLD
   ```

---

## 🧪 Tests

From this folder:

```bash
python -m unittest discover -s tests
```

---

## 🧑‍💻 Author

Created by Srijani-Das07 


