from playwright.sync_api import sync_playwright

def logout():
    with sync_playwright() as p:
        # Load browser with existing login session
        browser = p.chromium.launch(headless=False)
        context = browser.new_context(storage_state="auth.json")
        page = context.new_page()

        # Go to dashboard/home page
        page.goto("https://www.vtrader.io/app/dashboard")

        # -------------------------
        # Logout sequence
        # -------------------------

        page.wait_for_timeout(5000)
        # 1. Click the hamburger menu button
        page.wait_for_selector('button:has(svg)')
        page.click('button:has(svg)')
        page.wait_for_timeout(5000)

        # 2. Click the Logout button inside the menu
        page.wait_for_selector('button:has-text("Logout")')
        page.click('button:has-text("Logout")')
        page.wait_for_timeout(5000)

        # 3. Click "Yes, Logout!" button in the confirmation modal
        page.wait_for_selector('button:has-text("Yes, Logout!")')
        page.click('button:has-text("Yes, Logout!")')
        page.wait_for_timeout(5000)

        # Optional: wait for navigation to login page
        page.wait_for_url("**/login")  # Replace with actual login page URL if needed

        # Close browser
        browser.close()

if __name__ == "__main__":
    logout()
