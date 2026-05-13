# 🏗️ VTU Auto-Diary Architecture

This document describes the technical design and workflow of the VTU Auto-Diary automation system.

---

## 🛰️ System Overview

The project is built on a **Data-Driven Automation** pattern. It separates the content (what to submit) from the logic (how to submit).

```mermaid
graph TD
    A[Raw Text Entries] -->|convert.py| B(entries.json)
    B -->|fix_entries.py| C(Normalized entries.json)
    C -->|main.py| D{Selenium Engine}
    E[.env Credentials] --> D
    D -->|Web Interaction| F[VTU Portal]
```

---

## 📦 Core Components

### 1. The Automation Engine (`main.py`)
The heart of the project. It uses **Selenium WebDriver** to simulate human interaction with the VTU portal.
- **State Management**: It tracks the `START_DATE` to allow resuming from a specific point.
- **Dynamic Selectors**: Uses a mix of XPath and CSS Selectors to handle the React-based frontend of the VTU site.
- **Wait Strategies**: Implements `WebDriverWait` with custom conditions to handle varying network speeds.

### 2. Data Processor (`entries.json`)
A structured JSON array containing all diary entries. Each entry consists of:
- `date`: ISO format string.
- `work_summary`: Detailed description of the day's tasks.
- `hours_worked`: Floating point value.
- `learnings`: Key takeaways.
- `blockers`: Any challenges faced.
- `skills`: An array of validated skill tags.

### 3. Utility Layer
- **`convert.py`**: A simple parser that cleans up trailing commas and wraps JSON objects into an array.
- **`fix_entries.py`**: Implements a mapping logic to ensure that skills mentioned in the diary (like "flask" or "css") are translated into the specific labels accepted by the VTU portal (e.g., "Python" or "CSS").

---

## 🔄 Sequential Workflow

1.  **Initialization**: `main.py` loads `.env` variables and the `entries.json` file.
2.  **Login Phase**:
    - Opens Chrome via `webdriver-manager`.
    - Automatically injects credentials into the login form.
    - Waits for manual confirmation (Dashboard reach) to prevent CAPTCHA or multi-factor issues.
3.  **Submission Loop**:
    - **Step 1: Date & Internship Selection**: Navigates to the diary page, selects the internship from the dropdown, and opens the calendar.
    - **Calendar Logic**: Navigates months/years and finds the correct day while filtering out "outside" month days.
    - **Step 2: Form Entry**: Fills in the Work Summary, Hours, Learnings, and Blockers.
    - **Step 3: Multi-Select Skills**: Iterates through the skill list and uses the `React-Select` input to tag skills.
    - **Finalization**: Clicks "Save" and waits for the success state before proceeding to the next date.

---

## 🛡️ Security & Reliability

- **Credential Safety**: No passwords are hardcoded. Everything is managed via `.env` which is excluded by `.gitignore`.
- **Exception Handling**: Every entry submission is wrapped in a `try-except` block. If one day fails (e.g., a timeout), the script logs the error and moves to the next day, ensuring maximum progress.
- **Driver Management**: Uses `ChromeDriverManager` to ensure the correct version of ChromeDriver is always available without manual downloads.

---

## 🛠️ Build Process (Windows)

The `create_windows_exe.bat` file utilizes `PyInstaller` to bundle the Python environment and script into a single executable.
- **Frozen Path Handling**: `main.py` includes logic to detect if it's running as an `.exe` to correctly locate `entries.json` and `.env` in the same folder.
