# FRAMES

# HTML embedded inside another HTML
# When any locator is placed inside the frame, we cannot directly access the locator.
# First, we need to switch into the frame, then only we can access elements inside the frame.

# To switch into frame
# First, we have to check whether the frame is available in the DOM or not.
# R + click → View frame source
# Or
# Inspect → Ctrl + F → search for
# //iframe or //frameset, etc.
from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    browser = p.chromium.launch(headless=False)
    page = browser.new_page()
    page.goto('https://www.globalsqa.com/demo-site/draganddrop/#google_vignette')

    page.locator('//li[text()="Photo Manager"]').click()
    frame=page.frame_locator('(//iframe[@class="demo-frame"])[1]')
    image1=frame.locator('//img[@src="images/high_tatras_min.jpg"]')
    image2=frame.locator('//img[@src="images/high_tatras2_min.jpg"]')
    image3=frame.locator('//img[@src="images/high_tatras3_min.jpg"]')
    image4=frame.locator('//img[@src="images/high_tatras4_min.jpg"]')
    trash=frame.locator('//div[@id="trash"]')
    Li_Image=[image1,image2,image3,image4]
    for i in Li_Image:
        i.drag_to(trash)
    page.wait_for_timeout(4000)

    