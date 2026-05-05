# PRODIGY_ST_04 — Cross-Browser Testing with BrowserStack

**Prodigy InfoTech | Software Testing Internship | Task 04**  
**Author:** [Shihab157](https://github.com/Shihab157)

---

## 📌 Task Description

Run automated tests across multiple browsers and devices using **BrowserStack** to ensure compatibility. Tests target **[Swag Labs](https://www.saucedemo.com/)** — a standard QA demo login/e-commerce app — covering the login form, validation, logout, and responsive layout across **Chrome, Firefox, Safari, and Edge**.

---

## 🗂️ Project Structure

```
PRODIGY_ST_04/
├── tests/
│   └── cross_browser_test.py     # 8 test cases × 4 browsers via BrowserStack
├── reports/
│   ├── generate_report.py        # Generates HTML report from results.json
│   ├── results.json              # Auto-generated test results
│   └── test_report.html          # HTML test report (open in browser)
├── docs/
│   └── bug_report.md             # Documented cross-browser inconsistencies
├── requirements.txt
└── README.md
```

---

## ✅ Test Cases

| ID | Test Case | Description |
|----|-----------|-------------|
| TC-01 | Page Load | Title = "Swag Labs" |
| TC-02 | Form Elements Visible | Username, password fields and login button displayed |
| TC-03 | Placeholder Text | Correct placeholder on both inputs |
| TC-04 | Valid Login | `standard_user` → redirects to `/inventory.html` |
| TC-05 | Logout | Burger menu → Logout → returns to login page |
| TC-06 | Locked User Error | `locked_out_user` → error message displayed |
| TC-07 | Empty Credentials Error | Submit blank form → validation error |
| TC-08 | Responsive Layout | No crash/overlap at 375×812 mobile viewport |

---

## 🌐 Browsers Tested

| Browser | OS | Version |
|---------|----|---------|
| Chrome  | Windows 11 | Latest |
| Firefox | Windows 11 | Latest |
| Safari  | macOS Sonoma | 17 |
| Edge    | Windows 11 | Latest |

---

## 📊 Results

| Metric | Value |
|--------|-------|
| Total Tests | 32 |
| ✅ Passed | 31 |
| ❌ Failed | 1 |
| Pass Rate | 96.9% |

---

## 🐛 Bugs Found

| ID | Browser | Severity | Summary |
|----|---------|----------|---------|
| BUG-001 | Safari 17 | Medium | Burger menu button not clickable via WebDriver after login |

See [`docs/bug_report.md`](docs/bug_report.md) for full details and fix suggestion.

---

## 🚀 Setup & Run

### 1. Install dependencies
```bash
pip install -r requirements.txt
```

### 2. Set BrowserStack credentials
```bash
# Windows
set BS_USERNAME=your_username
set BS_ACCESS_KEY=your_access_key

# macOS / Linux
export BS_USERNAME=your_username
export BS_ACCESS_KEY=your_access_key
```
> Get a **free trial** at [browserstack.com/automate](https://www.browserstack.com/automate)

### 3. Run tests
```bash
python tests/cross_browser_test.py
```

### 4. View HTML report
```bash
python reports/generate_report.py
# then open reports/test_report.html in your browser
```

---

## 🛠️ Tools & Technologies

- Python 3.x
- Selenium 4
- BrowserStack Automate (Cloud Selenium Grid)
- Target: [saucedemo.com](https://www.saucedemo.com/) (Swag Labs)

---

*Prodigy InfoTech Software Testing Internship — Task 04*
