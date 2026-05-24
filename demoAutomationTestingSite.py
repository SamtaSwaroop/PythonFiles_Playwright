from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    browser=p.chromium.launch(headless=False,args=["--start-maximized"])
    context = browser.new_context(no_viewport=True)
    page=context.new_page()
    page.goto("https://demo.automationtesting.in/Register.html")
    page.wait_for_timeout(2000)
    # 'First name'
    page.locator('//input[@ng-model="FirstName"]').fill("Samta")
    page.wait_for_timeout(2000)
    #last name
    page.locator('//input[@ng-model="LastName"]').fill("Teresa")
    page.wait_for_timeout(2000)  
    #address
    page.locator('//textarea[@ng-model="Adress"]').fill("Vantage, Pune")  
    page.wait_for_timeout(2000)
    #email
    page.locator('//input[@ng-model="EmailAdress"]').fill("abcd@gmail.com")
    page.wait_for_timeout(2000)
    #phone
    page.locator('//input[@ng-model="Phone"]').fill("9908764321")
    page.wait_for_timeout(2000)
    #select gender
    page.locator('//input[@value="FeMale"]').check()
    page.wait_for_timeout(2000)
    #select hobbies
    page.locator('//input[@id="checkbox1"]').check()
    page.wait_for_timeout(2000)
    #select languages
    page.locator('//div[@id="msdd"]').click()
    Arabic=page.locator('//a[text()="Arabic"]')
    English=page.locator('//a[text()="English"]')
    Korean=page.locator('//a[text()="Korean"]')
    Li_lang=[Arabic,English,Korean]
    for i in Li_lang:
        i.click()
        page.wait_for_timeout(2000)
    page.locator('//label[text()="Languages"]').click()    
    page.wait_for_timeout(2000)  
    #select skills
    page.locator('//select[@ng-model="Skill"]').select_option('Client Server')
    page.wait_for_timeout(2000)
    #select country
    Country=page.locator('//span[@aria-labelledby="select2-country-container"]')
    Country.click()
    page.locator('//input[@role="textbox"]').type("Australia")
    Country.press("Enter")
    page.wait_for_timeout(2000)
    #DOB
    page.locator('//select[@ng-model="yearbox"]').click()
    page.locator('//select[@ng-model="yearbox"]').type("1985")
    page.wait_for_timeout(2000)
    page.locator('//select[@ng-model="yearbox"]').press("Enter")
    page.wait_for_timeout(3000)
    #month
    page.locator('//select[@ng-model="monthbox"]').click()
    page.wait_for_timeout(1000)
    page.locator('//select[@ng-model="monthbox"]').type("October")  
    page.locator('//select[@ng-model="monthbox"]').press('Enter')  
    page.wait_for_timeout(3000)
    #day
    page.locator('//select[@ng-model="daybox"]').click()
    page.locator('//select[@ng-model="daybox"]').type("6")
    page.locator('//select[@ng-model="daybox"]').press('Enter')
    page.wait_for_timeout(3000)
    #password
    page.locator('//input[@ng-model="Password"]').fill("abcdefg")
    page.wait_for_timeout(3000)
    page.locator('//input[@ng-model="CPassword"]').fill("abcdefg")
    page.wait_for_timeout(3000)
    #button
    page.locator('//button[@id="submitbtn"]').click()
    page.wait_for_timeout(5000)