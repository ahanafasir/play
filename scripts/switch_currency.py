from playwright.sync_api import sync_playwright

def switch_currency():
    with sync_playwright() as p:
        # Load browser with existing login session
        browser = p.chromium.launch(headless=False)
        context = browser.new_context(storage_state="auth.json")
        page = context.new_page()

        # Go to dashboard/home page
        page.goto("https://www.vtrader.io/app/dashboard")

        # Wait for the currency dropdown button
        page.wait_for_selector('button[aria-haspopup="listbox"]')
        page.wait_for_timeout(5000)

        # Click the dropdown
        page.click('button[aria-haspopup="listbox"]')

        # Wait for the options to render
        page.wait_for_selector('div[role="option"] >> text=USDT')

        # Click the USDT option
        page.click('div[role="option"] >> text=USDT')

        # Wait 5 seconds to see result
        page.wait_for_timeout(5000)
        browser.close()

if __name__ == "__main__":
    switch_currency()
