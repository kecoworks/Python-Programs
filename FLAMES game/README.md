#A FLAMES Game

A Python implementation of the classic **FLAMES** relationship game. The program compares two names, removes common letters, counts the remaining characters, and determines the relationship using the traditional FLAMES elimination algorithm.

##  Features :

- Accepts two names as input
- Removes common letters automatically
- Supports gender input
- Displays the relationship result
- Provides a compatibility message for certain outcomes
- Simple command-line interface

## 🛠️ Built With

- Python 3

## 📖 How It Works

1. Enter two names.
2. Enter the gender of both people.
3. The program removes common letters from both names.
4. Counts the remaining letters.
5. Uses the FLAMES algorithm to determine the final relationship.

### FLAMES Meaning

| Letter |  Meaning |
|--------|----------|
| F      | Friends  |
| L      | Love     |
| A      | Affection|
| M      | Marriage |
| E      | Enemy    |
| S      | Siblings |

##  Running the Program

```bash
python flames.py
```

## Example

```
Enter Name 1 : Keco
Enter Name 2 : Lizze

Result : Enemy
Not a Match
```

## Concepts Used

- Strings
- Lists
- Loops
- Conditional Statements
- Modulo Arithmetic
- User Input

## Future Improvements

- GUI using Tkinter
- Relationship history
- Better animations
- Multiple language support

## Author

**Kamesh G**