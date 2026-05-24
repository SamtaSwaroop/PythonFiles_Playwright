from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    browser = p.chromium.launch(headless=False)
    page = browser.new_page()
    page.goto("https://demo.automationtesting.in/Register.html")
    # page.wait_for_timeout(3000)
    page.locator('//input[@placeholder="First Name"]').fill("Samta")
    page.locator('//input[@placeholder="Last Name"]').fill("Teresa")
    # page.wait_for_timeout(3000)
    page.locator('//textarea[@ng-model="Adress"]').fill("Pune")
    page.locator('//input[@ng-model="EmailAdress"]').fill("abc@gmail.com")
    page.locator('//input[@ng-model="Phone"]').fill("123456789")
    page.locator('//input[@value="FeMale"]').click()
    page.wait_for_timeout(3000)
    page.locator('//input[@value="Cricket"]').click()
    page.wait_for_timeout(3000)
    page.locator('//input[@ng-model="Password"]').fill("abcd")
    page.locator('//input[@ng-model="CPassword"]').fill("abcd")
    page.wait_for_timeout(3000)
    page.locator('//button[@value="sign up"]').click()
    page.locator('//button[@value="Refresh"]').click()
    page.wait_for_timeout(3000)

    
# //input[@value="Male"]


# //input[@value="Movies"]
# //input[@value="Hockey"]



