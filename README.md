# 🎮 Word Raider

An interactive word-guessing game built with Python that challenges players to guess a 5-letter word in 6 attempts. This project demonstrates fundamental Python programming concepts including file I/O, control flow, data validation, and user interaction.

## 📋 Project Overview

**Word Raider** is a Wordle-style game that provides color-coded feedback after each guess, helping players narrow down the correct word. Built as part of the Introduction to Python Programming for Web Development course, this project showcases essential coding skills in an engaging, practical application.

## ✨ Features

- 🎯 **Random Word Selection** from a bank of 400+ five-letter words
- 🎨 **Color-Coded Feedback**:
  - 🟩 Green = Correct letter in correct position
  - 🟨 Yellow = Correct letter in wrong position
  - ⬜ Gray = Letter not in the word
- ✅ **Input Validation** with helpful error messages
- 📊 **Game State Tracking** showing guess history and remaining attempts
- 🔄 **Play Again** functionality for continuous gameplay
- 💻 **Clean Terminal UI** with formatted output

## 🚀 How to Run

1. **Ensure Python 3.x is installed** on your system
2. **Download the project files**:
   - `word_raider.py`
   - `words.txt`
3. **Navigate to the project directory** in your terminal
4. **Run the game**:
   ```bash
   python word_raider.py
   ```

## 🎲 How to Play

1. The game randomly selects a 5-letter word from the word bank
2. You have **6 attempts** to guess the word
3. After each guess, you'll receive color-coded feedback
4. Use the feedback to make smarter guesses
5. Win by guessing the correct word before running out of attempts!

## 🛠️ Technical Implementation

This project demonstrates the following Python skills:

### Step 1: Interactive Game Structure
- Welcome message with ASCII art
- Game loop with play-again functionality

### Step 2-3: File Handling
- Reading word bank from `words.txt`
- Error handling for missing files

### Step 4: State Management
- Variables tracking target word, attempts, and game status
- Lists storing guess history

### Step 5-6: Input Validation
- Length validation (exactly 5 letters)
- Character validation (letters only)
- Duplicate guess prevention
- Word bank verification

### Step 7: Data Standardization
- Converting all words to uppercase for consistent comparison

### Step 8: Word Comparison Algorithm
- Two-pass algorithm for accurate letter matching
- Proper handling of duplicate letters

### Step 9: Game State Updates
- Tracking remaining attempts
- Maintaining guess history with feedback

### Step 10: Win/Loss Detection
- Checking win condition after each guess
- Revealing target word on loss

### Step 11: Polish & Features
- Color-coded terminal output
- Clear user feedback
- Formatted game display

## 📁 Project Structure

```
word-raider/
│
├── word_raider.py    # Main game file
├── words.txt         # Word bank (400+ words)
├── README.md         # This file
└── requirements.txt  # Python dependencies
```

## 🎓 Skills Demonstrated

- ✅ Variables and data types (strings, integers, lists, booleans)
- ✅ Control flow (if/else statements, while loops)
- ✅ File I/O operations
- ✅ User input handling and validation
- ✅ String manipulation
- ✅ List operations
- ✅ Function design and organization
- ✅ Error handling
- ✅ Code documentation

## 🔮 Future Enhancements

Potential features for future versions:
- Difficulty levels (word length variations)
- Hint system
- Score tracking and statistics
- Multiplayer mode
- Custom word bank uploads
- Web-based interface

## 📝 Requirements

- Python 3.6 or higher
- No external libraries required (uses standard library only)

## 👨‍💻 Author

Created as a portfolio project demonstrating Python programming fundamentals.

## 📄 License

This project is open source and available for educational purposes.

---

**Enjoy playing Word Raider!** 🎮✨
