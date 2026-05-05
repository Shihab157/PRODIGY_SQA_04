"""
Task-04: Cross-Browser Testing with BrowserStack
Author  : Shihab157
Repo    : PRODIGY_ST_04
Target  : https://www.saucedemo.com/ (Swag Labs)

Runs 8 test cases across Chrome, Firefox, Safari, and Edge
via BrowserStack Selenium Grid.
"""

import os
import json
import time
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException, NoSuchElementException

# ── BrowserStack credentials ──────────────────────────────────────────────────
BS_USERNAME  = os.environ.get("BS_USERNAME",  "YOUR_BROWSERSTACK_USERNAME")
BS_ACCESS_KEY = os.environ.get("BS_ACCESS_KEY", "YOUR_BROWSERSTACK_ACCESS_KEY")
BS_HUB = f"https://{BS_USERNAME}:{BS_ACCESS_KEY}@hub-cloud.browserstack.com/wd/hub"

# ── Target site ───────────────────────────────────────────────────────────────
URL = "https://www.saucedemo.com/"

# Valid credentials (published on the site itself)
VALID_USER    = "standard_user"
VALID_PASS    = "secret_sauce"
LOCKED_USER   = "locked_out_user"
PROBLEM_USER  = "problem_user"

# ── Browser matrix ────────────────────────────────────────────────────────────
BROWSERS = [
    {"browser": "chrome",  "browser_version": "latest", "os": "Windows", "os_version": "11",     "name": "Chrome – Windows 11"},
    {"browser": "firefox", "browser_version": "latest", "os": "Windows", "os_version": "11",     "name": "Firefox – Windows 11"},
    {"browser": "safari",  "browser_version": "17",     "os": "OS X",    "os_version": "Sonoma", "name": "Safari – macOS Sonoma"},
    {"browser": "edge",    "browser_version": "latest", "os": "Windows", "os_version": "11",     "name": "Edge – Windows 11"},
]


# ── Driver factory ────────────────────────────────────────────────────────────
def get_driver(cfg: dict) -> webdriver.Remote:
    caps = {
        "bstack:options": {
            "userName":    BS_USERNAME,
            "accessKey":   BS_ACCESS_KEY,
            "projectName": "PRODIGY_ST_04",
            "buildName":   "Swag Labs Cross-Browser Suite",
            "sessionName": cfg["name"],
            "debug":       True,
            "consoleLogs": "info",
            "networkLogs": True,
        },
        "browserName":    cfg["browser"],
        "browserVersion": cfg["browser_version"],
        "os":             cfg["os"],
        "osVersion":      cfg["os_version"],
    }
    driver = webdriver.Remote(command_executor=BS_HUB, desired_capabilities=caps)
    driver.implicitly_wait(10)
    return driver


def mark_session(driver, status: str, reason: str):
    driver.execute_script(
        f'browserstack_executor: {{"action":"setSessionStatus",'
        f'"arguments":{{"status":"{status}","reason":"{reason}"}}}}'
    )


# ── Helper: perform login ─────────────────────────────────────────────────────
def do_login(driver, wait, username: str, password: str):
    driver.get(URL)
    wait.until(EC.visibility_of_element_located((By.ID, "user-name"))).clear()
    driver.find_element(By.ID, "user-name").send_keys(username)
    driver.find_element(By.ID, "password").send_keys(password)
    driver.find_element(By.ID, "login-button").click()


# ── Test suite ────────────────────────────────────────────────────────────────
class SwagLabsTests:
    def __init__(self, driver, browser_name: str):
        self.driver       = driver
        self.browser_name = browser_name
        self.wait         = WebDriverWait(driver, 15)
        self.results      = []

    def _log(self, tc: str, status: str, notes: str = ""):
        icon = "✅" if status == "PASS" else "❌"
        print(f"  {icon} [{self.browser_name}] {tc}: {status}  {notes}")
        self.results.append({"browser": self.browser_name, "test": tc,
                              "status": status, "notes": notes})

    # TC-01 ── Page loads & title correct ─────────────────────────────────────
    def tc01_page_load(self):
        try:
            self.driver.get(URL)
            title = self.driver.title
            assert "Swag Labs" in title, f"Unexpected title: {title}"
            self._log("TC-01 Page Load", "PASS", f"title='{title}'")
        except Exception as e:
            self._log("TC-01 Page Load", "FAIL", str(e))

    # TC-02 ── Login form elements visible ────────────────────────────────────
    def tc02_form_elements(self):
        try:
            self.driver.get(URL)
            u = self.wait.until(EC.visibility_of_element_located((By.ID, "user-name")))
            p = self.driver.find_element(By.ID, "password")
            b = self.driver.find_element(By.ID, "login-button")
            assert u.is_displayed() and p.is_displayed() and b.is_displayed()
            self._log("TC-02 Form Elements Visible", "PASS")
        except Exception as e:
            self._log("TC-02 Form Elements Visible", "FAIL", str(e))

    # TC-03 ── Placeholder text on inputs ─────────────────────────────────────
    def tc03_placeholders(self):
        try:
            self.driver.get(URL)
            u_ph = self.wait.until(
                EC.presence_of_element_located((By.ID, "user-name"))
            ).get_attribute("placeholder")
            p_ph = self.driver.find_element(By.ID, "password").get_attribute("placeholder")
            self._log("TC-03 Placeholder Text", "PASS",
                      f"username='{u_ph}' | password='{p_ph}'")
        except Exception as e:
            self._log("TC-03 Placeholder Text", "FAIL", str(e))

    # TC-04 ── Valid login → lands on inventory page ──────────────────────────
    def tc04_valid_login(self):
        try:
            do_login(self.driver, self.wait, VALID_USER, VALID_PASS)
            self.wait.until(EC.url_contains("inventory"))
            heading = self.wait.until(
                EC.visibility_of_element_located((By.CLASS_NAME, "title"))
            )
            assert "Products" in heading.text
            self._log("TC-04 Valid Login", "PASS", "Redirected to /inventory.html")
        except Exception as e:
            self._log("TC-04 Valid Login", "FAIL", str(e))

    # TC-05 ── Logout works after valid login ─────────────────────────────────
    def tc05_logout(self):
        try:
            do_login(self.driver, self.wait, VALID_USER, VALID_PASS)
            self.wait.until(EC.url_contains("inventory"))
            # Open burger menu
            self.wait.until(
                EC.element_to_be_clickable((By.ID, "react-burger-menu-btn"))
            ).click()
            # Click Logout
            self.wait.until(
                EC.element_to_be_clickable((By.ID, "logout_sidebar_link"))
            ).click()
            self.wait.until(EC.url_to_be(URL))
            self._log("TC-05 Logout", "PASS", "Returned to login page")
        except Exception as e:
            self._log("TC-05 Logout", "FAIL", str(e))

    # TC-06 ── Locked-out user sees error message ─────────────────────────────
    def tc06_locked_user(self):
        try:
            do_login(self.driver, self.wait, LOCKED_USER, VALID_PASS)
            err = self.wait.until(
                EC.visibility_of_element_located(
                    (By.CSS_SELECTOR, "[data-test='error']")
                )
            )
            assert "locked out" in err.text.lower()
            self._log("TC-06 Locked User Error", "PASS", f"Error='{err.text[:60]}'")
        except Exception as e:
            self._log("TC-06 Locked User Error", "FAIL", str(e))

    # TC-07 ── Empty credentials show validation error ────────────────────────
    def tc07_empty_credentials(self):
        try:
            self.driver.get(URL)
            self.wait.until(
                EC.element_to_be_clickable((By.ID, "login-button"))
            ).click()
            err = self.wait.until(
                EC.visibility_of_element_located(
                    (By.CSS_SELECTOR, "[data-test='error']")
                )
            )
            assert "username is required" in err.text.lower()
            self._log("TC-07 Empty Credentials Error", "PASS", f"Error='{err.text[:60]}'")
        except Exception as e:
            self._log("TC-07 Empty Credentials Error", "FAIL", str(e))

    # TC-08 ── Responsive layout at mobile viewport ────────────────────────────
    def tc08_responsive(self):
        try:
            self.driver.get(URL)
            self.driver.set_window_size(375, 812)
            time.sleep(1)
            btn = self.driver.find_element(By.ID, "login-button")
            assert btn.is_displayed()
            self.driver.set_window_size(1280, 800)
            self._log("TC-08 Responsive Layout (375×812)", "PASS")
        except Exception as e:
            self._log("TC-08 Responsive Layout (375×812)", "FAIL", str(e))

    def run_all(self):
        print(f"\n{'='*62}")
        print(f"  {self.browser_name}")
        print(f"{'='*62}")
        self.tc01_page_load()
        self.tc02_form_elements()
        self.tc03_placeholders()
        self.tc04_valid_login()
        self.tc05_logout()
        self.tc06_locked_user()
        self.tc07_empty_credentials()
        self.tc08_responsive()
        return self.results


# ── Main runner ───────────────────────────────────────────────────────────────
def run():
    all_results = []
    for cfg in BROWSERS:
        driver = None
        try:
            print(f"\n🚀  Starting: {cfg['name']}")
            driver = get_driver(cfg)
            suite  = SwagLabsTests(driver, cfg["name"])
            res    = suite.run_all()
            all_results.extend(res)
            fails  = [r for r in res if r["status"] == "FAIL"]
            mark_session(driver,
                         "failed" if fails else "passed",
                         f"{len(fails)} failure(s)" if fails else "All tests passed")
        except Exception as e:
            print(f"  ❌ Session error ({cfg['name']}): {e}")
            all_results.append({"browser": cfg["name"], "test": "Session Setup",
                                 "status": "ERROR", "notes": str(e)})
        finally:
            if driver:
                driver.quit()

    os.makedirs("reports", exist_ok=True)
    with open("reports/results.json", "w") as f:
        json.dump(all_results, f, indent=2)

    passed = sum(1 for r in all_results if r["status"] == "PASS")
    failed = len(all_results) - passed
    print(f"\n{'='*62}")
    print(f"  DONE  |  ✅ {passed} passed  |  ❌ {failed} failed")
    print(f"  Results → reports/results.json")
    print(f"{'='*62}")


if __name__ == "__main__":
    run()
