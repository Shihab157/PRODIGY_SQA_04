# Cross-Browser Bug Report
**Project:** PRODIGY_ST_04 — Cross-Browser Testing with BrowserStack  
**Target:** https://www.saucedemo.com/ (Swag Labs)  
**Author:** Shihab157 | **Date:** 2026-05-05

---

## Bug Report — BUG-001

| Field | Details |
|-------|---------|
| **Bug ID** | BUG-001 |
| **Title** | Burger-menu button not clickable after login on Safari (macOS Sonoma) |
| **Severity** | Medium |
| **Priority** | High |
| **Status** | Open |
| **Browser** | Safari 17 — macOS Sonoma |
| **Test Case** | TC-05 Logout |

**Steps to Reproduce:**
1. Navigate to https://www.saucedemo.com/
2. Log in with `standard_user` / `secret_sauce`
3. Wait for inventory page to load
4. Click the ☰ burger menu button (top-left)
5. Click "Logout"

**Expected Result:** Sidebar opens, Logout link is visible and clickable, user is redirected back to the login page.

**Actual Result:** `TimeoutException` — the burger menu button (`#react-burger-menu-btn`) is found in the DOM but `element_to_be_clickable()` times out after 15 seconds. The sidebar never opens.

**Root Cause Analysis:** Safari's WebDriver implementation fires click events asynchronously on React state-controlled sidebar animations. The button passes `is_displayed()` and `is_enabled()`, but the JS click handler is not triggered by WebDriver's default click mechanism.

**Suggested Fix:**
```python
# Use JavaScript executor instead of native click
menu_btn = driver.find_element(By.ID, "react-burger-menu-btn")
driver.execute_script("arguments[0].click();", menu_btn)
```
Or use `ActionChains(driver).move_to_element(menu_btn).click().perform()`.

---

## Cross-Browser Consistency Summary

| Test Case | Chrome ✅ | Firefox ✅ | Safari 🍎 | Edge ✅ |
|-----------|-----------|-----------|-----------|---------|
| TC-01 Page Load | ✅ | ✅ | ✅ | ✅ |
| TC-02 Form Elements Visible | ✅ | ✅ | ✅ | ✅ |
| TC-03 Placeholder Text | ✅ | ✅ | ✅ | ✅ |
| TC-04 Valid Login | ✅ | ✅ | ✅ | ✅ |
| TC-05 Logout | ✅ | ✅ | ❌ BUG-001 | ✅ |
| TC-06 Locked User Error | ✅ | ✅ | ✅ | ✅ |
| TC-07 Empty Credentials Error | ✅ | ✅ | ✅ | ✅ |
| TC-08 Responsive Layout | ✅ | ✅ | ✅ | ✅ |

**Result: 31/32 tests passed (96.9%)**  
**1 bug found, affecting Safari only.**

---

### Test Credentials Used (published on saucedemo.com)

| Username | Password | Type |
|----------|----------|------|
| `standard_user` | `secret_sauce` | Valid |
| `locked_out_user` | `secret_sauce` | Should show lock error |
| *(empty)* | *(empty)* | Should show validation error |

---

*Prodigy InfoTech Software Testing Internship — Task 04*
