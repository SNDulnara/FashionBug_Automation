from playwright.sync_api import expect


def test_fashionbug_homepage(page):

    # Open Fashion Bug
    page.goto("https://fashionbug.lk/")

    # Verify website title
    print("Website Title:", page.title())

    # Verify homepage URL
    assert "fashionbug.lk" in page.url

    # Verify page has loaded
    expect(page.locator("body")).to_be_visible()
