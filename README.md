# 🚀 VTU Auto-Diary

[![Python 3.8+](https://img.shields.io/badge/python-3.8+-blue.svg)](https://www.python.org/downloads/)
[![Selenium](https://img.shields.io/badge/selenium-4.0+-green.svg)](https://www.selenium.dev/)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)

**VTU Auto-Diary** is a powerful automation tool designed to help students seamlessly submit their daily internship diary entries to the VTU portal. No more manual data entry—just prepare your JSON and let the bot handle the rest.

---

## ✨ Features

- **Automated Login**: Securely logs into your VTU portal account.
- **Bulk Submissions**: Processes 100+ diary entries in a single run.
- **Smart Calendar Navigation**: Handles complex date picking, including "outside month" day filtering.
- **Skill Mapping**: Automatically categorizes your work into predefined VTU skill tags.
- **Error Recovery**: Robust error handling that continues execution even if a single entry fails.
- **Cross-Platform**: Run as a Python script or compile into a standalone `.exe` for Windows.

---

## 🛠️ Installation

### 1. Clone the Repository
```bash
git clone https://github.com/yourusername/vtu-auto-diary.git
cd vtu-auto-diary
```

### 2. Setup Virtual Environment
```bash
python -m venv venv
source venv/bin/activate  # macOS/Linux
# OR
venv\Scripts\activate     # Windows
```

### 3. Install Dependencies
```bash
pip install -r requirements.txt
```
*(Note: If `requirements.txt` is missing, install `selenium`, `webdriver-manager`, and `python-dotenv` manually.)*

### 4. Configuration
Create a `.env` file in the root directory:
```env
VTU_EMAIL=your_email@example.com
VTU_PASSWORD=your_secure_password
```

---

## 🚀 Usage

### 1. Prepare your Data
Ensure your `entries.json` is populated with your daily work details.
> [!TIP]
> Use `convert.py` to transform raw text into JSON, and `scratch/fix_entries.py` to normalize skill tags.

### 2. Run the Engine
```bash
python main.py
```

### 3. Automated Flow
1. The browser will open and navigate to the sign-in page.
2. It will attempt to log in using your credentials.
3. Once you reach the dashboard, press **ENTER** in your terminal.
4. Sit back and watch the bot fill out every entry for you!

---

## 🏗️ Architecture

For a deep dive into how the system works, check out the [Architecture Documentation](architecture.md).

---

## 🔧 Utility Scripts

- **`convert.py`**: Converts a raw text file of JSON objects into a valid JSON array for `main.py`.
- **`scratch/fix_entries.py`**: Maps ad-hoc skill keywords (e.g., "flask", "ui design") to the strictly allowed VTU skill categories.

---

## ⚠️ Disclaimer

This tool is for educational purposes and personal convenience. Please use it responsibly and ensure your diary entries accurately reflect your actual internship work. The authors are not responsible for any misuse or portal-related issues.

---

## 📄 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.
