import json
import time
import traceback
import os
import sys
from dotenv import load_dotenv

from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.support.ui import WebDriverWait, Select
from selenium.webdriver.support import expected_conditions as EC

# For automatic Chromedriver management
from webdriver_manager.chrome import ChromeDriverManager

# ----------------------------
# CONFIG & PATHS
# ----------------------------

# Handle paths for PyInstaller (for .exe/.app versions)
if getattr(sys, 'frozen', False):
    application_path = os.path.dirname(sys.executable)
else:
    application_path = os.path.dirname(os.path.abspath(__file__))

load_dotenv(os.path.join(application_path, ".env"))

VTU_URL = "https://vtu.internyet.in/dashboard/student/student-diary"
INTERNSHIP_NAME = "BMS CSE Research Centre"

# ----------------------------
# CREDENTIALS
# ----------------------------

VTU_EMAIL = os.getenv("VTU_EMAIL")
VTU_PASSWORD = os.getenv("VTU_PASSWORD")

if not VTU_EMAIL or not VTU_PASSWORD:
    print("\n--- VTU AUTOMATION SETUP ---")
    VTU_EMAIL = input("Enter your VTU Email: ").strip()
    VTU_PASSWORD = input("Enter your VTU Password: ").strip()
    print("----------------------------\n")

# ----------------------------
# LOAD JSON
# ----------------------------

entries_path = os.path.join(application_path, "entries.json")
if not os.path.exists(entries_path):
    print(f"ERROR: Could not find '{entries_path}'")
    print("Please make sure the 'entries.json' file is in the same folder as this program.")
    input("Press ENTER to exit...")
    sys.exit(1)

with open(entries_path, "r") as f:
    entries = json.load(f)

# ----------------------------
# DRIVER SETUP
# ----------------------------

print("Initializing browser...")
options = webdriver.ChromeOptions()
# options.add_experimental_option("detach", True)

# Use webdriver-manager to auto-install/update chromedriver
service = Service(ChromeDriverManager().install())
driver = webdriver.Chrome(service=service, options=options)
driver.maximize_window()

wait = WebDriverWait(driver, 20)

# ----------------------------
# LOGIN SECTION
# ----------------------------

driver.get("https://vtu.internyet.in/sign-in")

try:
    # Try to login automatically
    email_field = wait.until(EC.presence_of_element_located((By.ID, "email")))
    pass_field = driver.find_element(By.ID, "password")
    
    email_field.send_keys(VTU_EMAIL)
    pass_field.send_keys(VTU_PASSWORD)
    pass_field.send_keys(Keys.ENTER)
    
    print("Logged in successfully!")
except:
    print("\nCould not login automatically. Please login manually in the browser.")

input("\nOnce you are on the DASHBOARD, press ENTER here to start entries...")

# ----------------------------
# LOOP ENTRIES
# ----------------------------

# Set the starting date here (Default: January 20, 2026)
START_DATE = "2026-01-19"
start_index = 0
for idx, entry in enumerate(entries):
    if entry["date"] == START_DATE:
        start_index = idx
        break

for index, entry in enumerate(entries[start_index:], start=start_index):

    print(f"\nSubmitting {index+1}/{len(entries)}")

    try:
        # ====================================
        # NAVIGATE
        # ====================================
        driver.get(VTU_URL)
        
        # Wait for page to be ready
        wait.until(lambda d: d.execute_script('return document.readyState') == 'complete')
        time.sleep(2)

        # Check if we are actually on the right page. If not, click the sidebar link.
        try:
            # Wait for the "Select Internship" label to confirm we are on Step 1
            wait.until(EC.presence_of_element_located((By.XPATH, "//label[contains(., 'Select Internship')]")))
        except:
            print("   ⚠️ Not on Diary page. Attempting sidebar navigation...")
            try:
                # Find and click the "Internship Diary" link in the sidebar
                # Using a broad XPath to find the link by text
                diary_link = wait.until(EC.element_to_be_clickable((By.XPATH, "//a[contains(., 'Internship Diary')]")))
                driver.execute_script("arguments[0].click();", diary_link)
                time.sleep(2)
            except:
                print("   ❌ Could not navigate automatically. Please click 'Internship Diary' manually.")
                input("Press ENTER after you are on the 'Select Internship' page...")

        # Handle Notice Modal if it exists
        try:
            close_btn = driver.find_element(By.XPATH, "//button[contains(text(), 'Close') or contains(text(), 'Dismiss')]")
            driver.execute_script("arguments[0].click();", close_btn)
            time.sleep(1)
        except:
            pass

        # ====================================
        # INTERNSHIP DROPDOWN
        # ====================================

        internship_btn = wait.until(
            EC.presence_of_element_located((By.ID, "internship_id"))
        )

        driver.execute_script("arguments[0].click();", internship_btn)

        time.sleep(1)

        option = wait.until(
            EC.element_to_be_clickable(
                (By.XPATH, "//div[@role='option' and contains(., 'BMS CSE Research Centre')]")
            )
        )

        option.click()

        time.sleep(1)

        # ====================================
        # DATE PICKER
        # ====================================

        yyyy, mm, dd = entry["date"].split("-")

        target_day = str(int(dd))

        month_map = {
            "01": "Jan", "02": "Feb", "03": "Mar", "04": "Apr",
            "05": "May", "06": "Jun", "07": "Jul", "08": "Aug",
            "09": "Sep", "10": "Oct", "11": "Nov", "12": "Dec"
        }

        target_month_name = month_map[mm]

        # open calendar
        date_btn = wait.until(
            EC.element_to_be_clickable(
                (By.XPATH, "//button[contains(., 'Pick a Date')]")
            )
        )

        driver.execute_script("arguments[0].click();", date_btn)

        time.sleep(1)

        # Select Month using JavaScript
        month_dropdown = wait.until(
            EC.presence_of_element_located((By.CLASS_NAME, "rdp-months_dropdown"))
        )
        target_month_index = str(int(mm) - 1)
        driver.execute_script(
            "arguments[0].value = arguments[1]; "
            "arguments[0].dispatchEvent(new Event('change', { bubbles: true })); "
            "arguments[0].dispatchEvent(new Event('input', { bubbles: true }));",
            month_dropdown, target_month_index
        )
        
        # Select Year using JavaScript
        year_dropdown = wait.until(
            EC.presence_of_element_located((By.CLASS_NAME, "rdp-years_dropdown"))
        )
        driver.execute_script(
            "arguments[0].value = arguments[1]; "
            "arguments[0].dispatchEvent(new Event('change', { bubbles: true })); "
            "arguments[0].dispatchEvent(new Event('input', { bubbles: true }));",
            year_dropdown, yyyy
        )
        
        time.sleep(1.5)

        # click day
        day_buttons = wait.until(
            EC.presence_of_all_elements_located((By.CLASS_NAME, "rdp-day_button"))
        )
        
        found = False
        target_month_full = target_month_name # e.g. "Jan" or "January"
        
        for btn in day_buttons:
            # Get the accessibility label which usually contains the full date (e.g. "January 28th, 2026")
            label = btn.get_attribute("aria-label") or btn.get_attribute("title") or ""
            text = btn.text.strip()
            
            # Check if this button matches our day AND it belongs to the target month/year
            # We check that the label contains the month name and the year
            if text == target_day:
                # If the label mentions the target month (e.g. "Jan" or "January") 
                # AND it doesn't mention the previous month
                if target_month_name in label and yyyy in label:
                    btn.click()
                    found = True
                    break
                # Fallback: if no label, use the 'outside' check we had
                elif not label:
                    classes = btn.get_attribute("class")
                    if "outside" not in classes:
                        btn.click()
                        found = True
                        break
        
        if not found:
            # Final fallback: just click the last one that matches the text if we are desperate
            for btn in reversed(day_buttons):
                if btn.text.strip() == target_day:
                    classes = btn.get_attribute("class")
                    if "outside" not in classes:
                        btn.click()
                        found = True
                        break
            
            if not found:
                raise Exception(f"Day {target_day} ({target_month_name} {yyyy}) not found in calendar")

        time.sleep(2)

        # ====================================
        # CONTINUE
        # ====================================

        continue_btn = wait.until(
            EC.element_to_be_clickable(
                (By.XPATH, "//button[contains(normalize-space(), 'Continue')]")
            )
        )

        # Try regular click first, then script click if needed
        try:
            continue_btn.click()
        except:
            driver.execute_script("arguments[0].click();", continue_btn)

        # CRITICAL: Wait for the NEXT page (Step 2) to load
        wait.until(
            EC.presence_of_element_located((By.NAME, "description"))
        )
        time.sleep(1)

        # ====================================
        # WORK SUMMARY
        # ====================================

        work_summary = wait.until(
            EC.presence_of_element_located(
                (By.NAME, "description")
            )
        )

        work_summary.clear()

        work_summary.send_keys(entry["work_summary"])

        # ====================================
        # HOURS
        # ====================================

        hours_input = driver.find_element(
            By.CSS_SELECTOR,
            "input[type='number']"
        )

        hours_input.clear()

        hours_input.send_keys(entry["hours_worked"])

        # ====================================
        # LEARNINGS
        # ====================================

        learnings = driver.find_element(
            By.NAME,
            "learnings"
        )

        learnings.clear()

        learnings.send_keys(entry["learnings"])

        # ====================================
        # BLOCKERS
        # ====================================

        blockers = driver.find_element(
            By.NAME,
            "blockers"
        )

        blockers.clear()

        blockers.send_keys(entry["blockers"])

        # ====================================
        # SKILLS
        # ====================================

        for skill in entry["skills"]:
            skills_input = wait.until(
                EC.presence_of_element_located((By.CSS_SELECTOR, "div[class*='react-select'] input"))
            )
            skills_input.send_keys(skill)
            time.sleep(1)
            skills_input.send_keys(Keys.ENTER)
            time.sleep(0.5)

        # ====================================
        # SAVE
        # ====================================

        save_btn = wait.until(
            EC.element_to_be_clickable(
                (By.XPATH, "//button[contains(normalize-space(), 'Save')]")
            )
        )

        driver.execute_script("arguments[0].click();", save_btn)

        print(f"Submitted: {entry['date']}")

        time.sleep(2)

    except Exception as e:
        print(f"\nERROR at {entry['date']}")
        traceback.print_exc()
        time.sleep(3)

print("\n--- ALL ENTRIES PROCESSED ---")
driver.quit()

