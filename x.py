from playwright.sync_api import sync_playwright

URL = "https://es.scribd.com/document/692768035/Minnion-Navidad-1"
COOKIE_BTN = "button.osano-cm-button--type_accept"

with sync_playwright() as p:
    browser = p.chromium.launch(
        headless=False
    )
    page = browser.new_page()
    page.goto(URL)
    page.screenshot(path='demo.png')
    input('X: ')