import string

# Get file name from user
filename = input("Enter file name: ")

try:
    # Read the text file
    with open(filename, "r") as file:
        text = file.read()

    # 1. Count total characters
    character_count = len(text)

    # 2. Clean words and count total words
    words = []

    for word in text.split():
        word = word.lower().strip(string.punctuation)

        if word:
            words.append(word)

    word_count = len(words)

    # 3. Count total lines
    lines = text.splitlines()
    line_count = len(lines)

    # 4. Count frequency of each word
    word_frequency = {}

    for word in words:

        if word in word_frequency:
            word_frequency[word] += 1
        else:
            word_frequency[word] = 1

    # 5. Find the most frequently used word
    highest_frequency = 0
    most_frequent_word = None

    for word in word_frequency:

        if word_frequency[word] > highest_frequency:
            highest_frequency = word_frequency[word]
            most_frequent_word = word

    # 6. Display the final report
    print("\n========== TEXT FILE ANALYZER ==========")

    print("File Name:", filename)
    print("Total Words:", word_count)
    print("Total Lines:", line_count)
    print("Total Characters:", character_count)

    if most_frequent_word is not None:
        print("Most Frequent Word:", most_frequent_word)
        print("Frequency:", highest_frequency)
    else:
        print("No words found.")

    print("========================================")

except FileNotFoundError:
    print(f"Error: {filename} not found. Please check the file name.")