# //a[@id="login2"]
# //input[@id="loginusername"]
# //input[@id="loginpassword"]
# //button[@onclick="logIn()"]

from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    browser = p.chromium.launch(headless=False)
    page = browser.new_page()
    page.goto("https://www.demoblaze.com/")
    page.locator('//a[@id="login2"]').click()
    page.locator('//input[@id="loginusername"]').fill("Samta")
    page.locator('//input[@id="loginpassword"]').fill("abcd")
    page.locator('//button[@onclick="logIn()"]').click()
    page.wait_for_timeout(3000)

    #select laptop
    page.locator('//a[text()="Laptops"]').click()
    page.locator('//a[text()="Sony vaio i5"]').click()
    page.locator('//a[text()="Add to cart"]').click()
    page.wait_for_timeout(3000)


  