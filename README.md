## Overview

This repository features a **Python Deadline Countdown Timer Utility**, a command-line application designed to calculate the exact remaining time until a user-defined goal's deadline. Developed with robust error handling and clear user interaction, this project serves as a practical demonstration of fundamental Python programming skills, including date and time manipulation.

## Features and Technical Highlights

* **`datetime` Module Proficiency:** Demonstrates effective use of Python's built-in `datetime` library, utilizing `datetime.strptime()` for parsing user input and performing accurate date arithmetic.
* **Structured Input Parsing:** Employs string manipulation to cleanly separate the user's goal description from the target deadline.
* **Robust Error Handling:** Features a `try-except ValueError` block to gracefully handle scenarios where the user provides an invalid date format, ensuring the program does not crash and provides actionable feedback.
* **Conditional Output:** Includes logic to check if the deadline has already passed, providing appropriate feedback to the user.
* **Simple, Interactive CLI:** Runs in a continuous `while` loop, offering a clear, interactive command-line interface (CLI).

## How to Run the Project

### Prerequisites

You need to have **Python 3** installed on your system.

### Running the Script

1.  **Clone the repository:**
    ```bash
    git clone [Your Repository URL]
    cd [Project Folder Name]
    ```
2.  **Execute the script:**
    ```bash
    python Deadline_Timer.py
    ```

### Usage

The program will prompt you to enter your goal and deadline separated by a colon, using the specified date format:

**Format:** `goal:dd.mm.yyyy`

**Example Input:**

Enter your goal with a deadline separated by a colon (goal:dd.mm.yyyy): Submit Project Report:15.12.2025

**To exit the program, type `exit` when prompted.**

## Technologies Used

* **Language:** Python 3.x
* **Libraries:** `datetime`
