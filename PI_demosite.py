# //input[@id="dateOfBirthInput"]
from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    browser=p.chromium.launch(headless=False)    
    context = browser.new_context(viewport={"width": 1920, "height": 1080})
    page=context.new_page()
    page.goto("https://demoqa.com/automation-practice-form")
    #Name
    page.locator('//input[@id="firstName"]').fill("Samta")
    page.locator('//input[@id="lastName"]').fill("Teresa")
    #email   
    page.locator('//input[@id="userEmail"]').fill("abcd@gmail.com")
    #gender
    page.locator('//input[@value="Female"]').click()
    page.wait_for_timeout(2000) 
    #mobile no.
    page.locator('//input[@id="userNumber"]').fill("9788670954")    
    #DOB
    page.locator('//input[@id="dateOfBirthInput"]').fill("06 Oct 1985")
    page.locator('//input[@id="firstName"]').click()
    #Subjects
    page.wait_for_timeout(2000)
    page.locator('//div[@class="subjects-auto-complete__input-container css-19bb58m"]').click()
    page.wait_for_timeout(2000)
    page.locator('//div[@class="subjects-auto-complete__input-container css-19bb58m"]').type("Physics") 
    page.wait_for_timeout(2000)
    page.keyboard.press('Tab')
    page.wait_for_timeout(2000)    
    page.locator('//div[@class="subjects-auto-complete__input-container css-19bb58m"]').type("Maths") 
    page.wait_for_timeout(2000)    
    page.keyboard.press('Tab')
    page.wait_for_timeout(2000)
    page.locator('//div[@class="subjects-auto-complete__input-container css-19bb58m"]').type("Chemistry") 
    page.wait_for_timeout(2000)    
    page.keyboard.press('Tab')
    page.wait_for_timeout(2000)    
    #select hobbies as Sports
    page.locator('//input[@id="hobbies-checkbox-1"]').check()    
    #select sate
    page.locator('//div[@class="css-19bb58m"]').click()
    page.wait_for_timeout(2000)     
    page.locator('//div[@class="css-19bb58m"]').type("Uttar Pradesh")
    page.wait_for_timeout(2000)     
    page.keyboard.press("Tab")
    page.wait_for_timeout(2000)     
    page.locator('//div[@class="css-19bb58m"]').nth(1).click()
    page.wait_for_timeout(2000)     
    page.locator('//div[@class="css-19bb58m"]').nth(1).type("Agra")
    page.wait_for_timeout(2000)     
    page.keyboard.press("Tab")
    page.wait_for_timeout(2000)
    page.locator('//textarea[@id="currentAddress"]').fill("Pune")
    page.wait_for_timeout(2000)    
    #click on Submit button
    page.locator('//button[@id="submit"]').click()   
    page.wait_for_timeout(2000)