import os

from selenium import webdriver
from selenium.common import NoSuchElementException
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as ec

ACCOUNT_EMAIL = "jiloke15@gmail.com"  # The email you registered with
ACCOUNT_PASSWORD = "JupiterJil@3"      # The password you used during registration
GYM_URL = "https://appbrewery.github.io/gym/"

chrome_options = webdriver.ChromeOptions()
chrome_options.add_experimental_option("detach", True)

user_data_dir = os.path.join(os.getcwd(), "chrome_profile")
chrome_options.add_argument(f"--user-data-dir={user_data_dir}")

driver = webdriver.Chrome(options=chrome_options)
driver.get(GYM_URL)

wait = WebDriverWait(driver, 10)

# 1️⃣ Click the initial Login button
login_menu_button = wait.until(
    ec.element_to_be_clickable((By.XPATH, '//*[@id="home-page"]/section[1]/div/div/a[1]/button'))
)
login_menu_button.click()

# 2️⃣ Wait for username field to appear (modal or new page)
email_input = wait.until(
    ec.element_to_be_clickable((By.NAME, "email"))
)
email_input.clear()
email_input.send_keys(ACCOUNT_EMAIL)

# 3️⃣ Fill password
password_input = driver.find_element(By.NAME, "password")
password_input.clear()
password_input.send_keys(ACCOUNT_PASSWORD)

# 4️⃣ Click final Login / Submit button
login_button = wait.until(
    ec.element_to_be_clickable((By.XPATH, '//*[@id="submit-button"]'))
)
login_button.click()

wait.until(ec.presence_of_element_located((By.ID, "schedule-page")))



def book_class(day_prefix, time_24h):
    tuesday_header = wait.until(
        ec.presence_of_element_located(
            (By.CSS_SELECTOR, f"h2[id^='day-title-{day_prefix}']")
        )
    )
    tuesday_section = tuesday_header.find_element(By.XPATH, "./ancestor::div[starts-with(@id, 'day-group')]")
    six_pm_class = tuesday_section.find_element(
        By.CSS_SELECTOR,
        f"div[id*='-{time_24h}']"
    )

    try:
        book_button = six_pm_class.find_element(
            By.XPATH, f'.//button[contains(@id, "-{time_24h}")]'
        )

        button_text = book_button.text.lower()

        if not book_button.is_enabled():
            print("✅ Class is already booked (button disabled).")
            return
        if "booked" in button_text:
            print("✅ Class is already booked.")
            return
        if "waitlisted" in button_text:
            print("✅ Class is already waitlisted.")
            return
        if "join waitlist" in button_text:
            wait.until(ec.element_to_be_clickable(book_button)).click()
            print("✅ Joined waitlist.")
            return

        wait.until(ec.element_to_be_clickable(book_button)).click()
        print("✅ Class is booked successfully.")

    except NoSuchElementException:
        # Button does not exist at all
        print("ℹ️ Booking button not found — class may already be booked or unavailable.")

book_class("tue", "1900")





