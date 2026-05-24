#types
# 1.Dropdown with select tagname
# 2.Mouse hover dropdown
# 3.dropdown with customized functionality like search bar
#Multi select dropdown

# Skills and DOB

from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    browser = p.chromium.launch(headless=False)
    page = browser.new_page()
    page.goto("https://demo.automationtesting.in/Register.html")
    page.wait_for_timeout(3000)
    # page.locator('//select[@ng-model="Skill"]').select_option("Android")
    # page.wait_for_timeout(3000)

    choosefile=('//input[@id="imagesrc"]')
    # choosefile.click()
    page.set_input_files(choosefile,"C://Users//TERESAS//Desktop//invest.txt")

    page.wait_for_timeout(3000)

    languages=page.locator('//div[@id="msdd"]')
    languages.click()
    Arabic=page.locator('//a[text()="Arabic"]')
    Bulgarian=page.locator('//a[text()="Bulgarian"]')
    Catalan=page.locator('//a[text()="Catalan"]')
    li_lang=[Arabic,Bulgarian,Catalan]
    for i in li_lang:
        i.click()
        page.wait_for_timeout(2000)
    page.locator('//label[text()="Skills"]').click()

    SelectCountry=page.locator('//span[@aria-labelledby="select2-country-container"]')  
    SelectCountry.click()
    page.wait_for_timeout(2000)
    typeCountry=page.locator('//input[@role="textbox"]')
    typeCountry.type("Australia")
    typeCountry.press('Enter')
    page.wait_for_timeout(5000)


