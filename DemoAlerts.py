from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    browser = p.chromium.launch(headless=False)
    page = browser.new_page()
    page.goto("https://demo.automationtesting.in/Alerts.html")
    page.wait_for_timeout(3000)

    ClickButtontodispaly=page.locator('//button[@onclick="alertbox()"]')
    page.once("dialog", lambda dialog: dialog.accept())
    ClickButtontodispaly.click()
    page.wait_for_timeout(2000)

    AlertwithOkandCancel=page.locator('//a[@href="#CancelTab"]')
    AlertwithOkandCancel.click()
    page.wait_for_timeout(2000)
    page.once("dialog", lambda dialog: dialog.dismiss())
    AlertButton_confirmBox=page.locator('//button[@onclick="confirmbox()"]')
    AlertButton_confirmBox.click()

    #trxt box
    
    AlertWithTextbox=page.locator('//a[@href="#Textbox"]')
    AlertWithTextbox.click()
    page.wait_for_timeout(2000)
    page.once("dialog", lambda dialog: dialog.accept("Samta"))
    Button_AlertWithTextbox=page.locator('//button[text()="click the button to demonstrate the prompt box "]')
    Button_AlertWithTextbox.click()
    page.wait_for_timeout(4000)

    # page.once("dialog", lambda dialog: dialog.accept())