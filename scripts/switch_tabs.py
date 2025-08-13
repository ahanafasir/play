from playwright.sync_api import sync_playwright

def switch_tabs():
    with sync_playwright() as p:
        # Load browser with existing login session
        browser = p.chromium.launch(headless=False)
        context = browser.new_context(storage_state="auth.json")
        page = context.new_page()

        # Go to dashboard/home page
        page.goto("https://www.vtrader.io/app/dashboard")

        # List of tab names as displayed
        tabs = ["Dashboard", "Orders", "Trade", "Add Funds", "Withdraw Funds", "Staking"]

        for tab_name in tabs:
            # Wait for the tab to appear
            page.wait_for_selector(f'text="{tab_name}"')

            # Click the tab
            page.click(f'text="{tab_name}"')

            # Optional: wait for content to load
            page.wait_for_timeout(10000)  # 10 seconds

        # Wait a bit before closing
        page.wait_for_timeout(5000)
        browser.close()

if __name__ == "__main__":
    switch_tabs()
