from playwright.sync_api import sync_playwright

with sync_playwright() as p:

    # Launch Chromium browser
    browser = p.chromium.launch(headless=False)

    # Create a new browser page
    page = browser.new_page()

    # Open Fashion Bug website
    page.goto("https://fashionbug.lk/")

    # Print website title
    print("Website Title:", page.title())

    # Print current URL
    print("Current URL:", page.url)

    # Take a screenshot
    page.screenshot(path="screenshots/homepage.png")

    # Keep browser open until user presses Enter
    input("Press ENTER to close the browser...")

    # Close browser
    browser.close()
