#WEB Elements

# 1) Edit box- basic text control that enables a user to type a small amount of text
# 2)Link : hyperlink and connects one web page to another. It allows the user to click their way from page to page
#3)Button: This is a clickable button, which can be used in forms and places in the documents that needs a simple , standard button fuvtionality.
#4) Image: It helps in performing actions on images like clicking on the image link or the image button, etc.
#5) Text ares: It is an inline element used to designate a plain text editing control containing multiple lines.
#6)Check Box: It is a selection box which is a small interactive box that can be toggled 
#Radio Button:an option button which is a graphical control element that allows the user to choose only one predefined set of mutually exclusive sption
#Dropdown List

from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    browser = p.chromium.launch(headless=False)
    page = browser.new_page()
    page.goto("https://www.google.com/")
    page.wait_for_timeout(3000)

#Locators
# Xpath is one of the locator available in webpage.
# / -> absolut path (it find the web element from the top of the downstream)
# //-> Relative path(finds the welement from the partivular tag.)

# Reasons for going to xpath
#     1)for validating the locator.(We can chevk this on welemt by Ctrl+F)
#     2)When id, classname,name is not present
# general syntax:
# //tagName[@attributeName='atrributeValue']

# if there is more than one attribute value is same for same attribute names in the web element then we have to go for index (match with more than one locator)

# general syntax:
# (//tagName[@attributeName='attributeValue'])[2]

# When we try to find locator, if only text is present there then we go for text

# text()
# //tagName[text()='textname']
# contains()
# //tagName[contains (text(),'partially text')]

# contains() using attributes
# //tagName[contains(@attributeName,'attributeValue')]



