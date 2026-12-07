# 🗳️ Voting Eligibility System

A console-based Python 3 program that checks whether a person is eligible to vote in India. The user enters a name, an age and citizenship status, and the program reports the result with a reason when the person is not eligible.

## 📖 About the Project

A person is eligible to vote if they are **at least 18 years old** and an **Indian citizen**. If not, the program explains why and, for under-age voters, shows how many years are left until they become eligible. Several voters can be checked in a single run. The project practises functions, conditions, loops and exception handling.

## 📋 Project Details

| Field | Details |
|---|---|
| Project Title | Voting Eligibility System |
| Student Name | Md Asif Khan |
| ERP ID | RU-26-02527 |
| Email | md.asif.khan@rungta.org |
| Section | B2 |
| P.S. No. | 2 |

## 🎯 Features

- Takes name, age and citizenship as input
- Checks the two eligibility rules: age 18 or above, and Indian citizen
- Shows the number of years left for voters under 18
- Shows the reason when the person is not a citizen
- Rejects non-numeric age and ages outside 0–120
- Accepts only `y` or `n` for citizenship (upper or lower case)
- Option to check another voter without restarting

## 🧠 Concepts Used

- Function: `check_eligibility(name, age, citizen)`
- `while True` loop with `break` and `continue`
- `if` conditions with logical operators (`and`, `or`)
- `try` / `except ValueError` for input validation
- Type conversion with `int()`
- String handling with `.lower()`

## ⚙️ Requirements

Python 3.x (no external libraries needed). Check your version with `python --version`.

## ▶️ How to Run

Save the program as `voting_eligibility_system.py`, open a terminal in the same folder and run:

```bash
python voting_eligibility_system.py
```

## 🎮 Controls

Type the requested value and press Enter.

| Prompt | Accepted input |
|---|---|
| Enter name | Any text |
| Enter age | Whole number from 0 to 120 |
| Indian citizen (y/n) | `y` or `n` |
| Check another voter? (y/n) | `y` to continue; anything else exits |

### Sample Run

```
Enter name: Riya
Enter age: 16
Indian citizen (y/n): y
Riya is not eligible to vote.
Years left to become eligible: 2
Check another voter? (y/n): n
```

## 🧪 Test Cases

| No. | Test | Input (name, age, citizen) | Expected Output |
|---|---|---|---|
| 1 | Eligible adult citizen | Asif, 20, y | Asif is eligible to vote. |
| 2 | Exactly 18 years old | Asif, 18, y | Asif is eligible to vote. |
| 3 | Under 18, citizen | Riya, 16, y | Riya is not eligible to vote. Years left to become eligible: 2 |
| 4 | Adult, not a citizen | Sam, 25, n | Sam is not eligible to vote. Reason: Not an Indian citizen. |
| 5 | Under 18 and not a citizen | Tom, 15, n | Tom is not eligible to vote. Years left to become eligible: 3 and Reason: Not an Indian citizen. |
| 6 | Non-numeric age | abc | Invalid input. Enter a whole number for age. |
| 7 | Negative age | -5 | Invalid age. Age must be between 0 and 120. |
| 8 | Age above 120 | 121 | Invalid age. Age must be between 0 and 120. |
| 9 | Invalid citizenship input | x | Invalid citizenship input. Enter y or n. |
| 10 | Uppercase citizenship | Asif, 20, Y | Asif is eligible to vote. |
| 11 | Check another voter | y after a result | The program asks for a new name |
| 12 | Exit program | n after a result | The program ends |

## 🔍 How It Works

1. The program asks for the voter's name.
2. The age is converted to an integer; a non-number triggers the `except ValueError` block.
3. Ages below 0 or above 120 are rejected and the questions restart.
4. Citizenship is read, converted to lower case and checked for `y` or `n`.
5. `check_eligibility()` tests `age >= 18 and citizen == "y"`.
6. If the person is not eligible, the function prints the years left (if under 18) and the reason (if not a citizen).
7. The user is asked whether to check another voter; any answer other than `y` ends the program.

## 📁 Project Structure

```
voting-eligibility-system/
├── voting_eligibility_system.py
└── README.md
```

## 🚀 Possible Improvements

- Store the checked voters in a file or list and show a summary
- Validate the name field (no empty names)
- Add a date-of-birth input and calculate age automatically
- Graphical version using Tkinter

## ✅ Conclusion

This project demonstrates basic Python programming concepts through a simple voting eligibility checker with input validation, clear reasons for ineligibility and repeat checking.

## 👨‍🏫 Project Mentor

Mentored by: Mr. Satyaprakash Sethy  
GitHub: @SARYAPRAKASHSETHY  
Role: Python Mentor / Technical Guide
