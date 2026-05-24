url="https://opensource-demo.orangehrmlive.com/web/index.php/auth/login"
from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    browser=p.chromium.launch(headless=False)    
    context = browser.new_context(viewport={"width": 1920, "height": 1080})
    page=context.new_page()
    page.goto(url)
    page.locator('//input[@name="username"]').fill("Admin")
    page.wait_for_timeout(3000)
    page.locator('//input[@name="password"]').fill("admin123")
    page.wait_for_timeout(3000)
    page.screenshot(path="s1.png")
    page.locator('//button[@type="submit"]').click()    
    page.wait_for_timeout(3000)
    page.go_back()
    page.wait_for_timeout(3000)
    page.go_forward()    
    page.wait_for_timeout(3000)
    page.screenshot(path="s2.png")
    page.reload()       
    page.wait_for_timeout(1000)
    page.screenshot(path="s3.png")

    #screenshot before login