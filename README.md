# Practice Test Automation — Login E2E (Selenium)

End-to-end checks for the Practice Test Automation login page.

**URL:** https://practice-login-page-for-test-automation.onrender.com/practice-test-login/

## ✅ What this tests
- **Test 1 — Positive login:** valid username/password → success page + "Log out" visible
- **Test 2 — Negative username:** invalid username → error "Your username is invalid!"
- **Test 3 — Negative password:** invalid password → error "Your password is invalid!"

## 🛠 Tech
- Python 3.10+  
- Selenium WebDriver (Chrome)  
- Explicit waits (`WebDriverWait`) for reliability

## 📂 Project structure

1. Install Python: https://www.python.org/downloads/
2. Create a virtual env (optional but recommended):
   ```bash
   python -m venv .venv
   source .venv/bin/activate   # Windows: .venv\Scripts\activate

## 📂 Selenium Installation
pip install -r selenium
