from playwright.sync_api import sync_playwright
from dotenv import load_dotenv
import os

load_dotenv()
USERNAME = os.getenv("VTRADER_USERNAME")
PASSWORD = os.getenv("VTRADER_PASSWORD")

def run():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=False)
        page = browser.new_page()
        page.goto("https://www.vtrader.io/app/login")

        # Wait a bit for page to start rendering
        page.wait_for_timeout(1000)

        # Fill in the login form
        page.wait_for_selector('input[placeholder="Email"]')
        page.fill('input[placeholder="Email"]', USERNAME)
        page.wait_for_timeout(500)
        page.fill('input[placeholder="Password"]', PASSWORD)
        page.wait_for_timeout(500)

        # Click login
        page.click('button[type="submit"]')
        page.wait_for_timeout(2000)

        # Wait for page to load after login
        page.wait_for_load_state("networkidle")
        page.wait_for_timeout(1000)

        # Wait 10 seconds before closing browser
        page.wait_for_timeout(10000)

        # Save storage state to reuse in next script
        page.context.storage_state(path="auth.json")


        # Wait 10 seconds before closing browser
        page.wait_for_timeout(10000)
        browser.close()

if __name__ == "__main__":
    run()
