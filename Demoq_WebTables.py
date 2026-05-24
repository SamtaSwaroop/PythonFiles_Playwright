#Html web table

# table

# tbody
# tr ->row
# th->header of table
# td->column of table



from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    browser = p.chromium.launch(headless=False)
    page = browser.new_page()
    page.goto("https://demoqa.com/webtables")
    #-- For 
    # page.goto("https://testautomationpractice.blogspot.com/")
    page.wait_for_timeout(3000)
    # web_Table_Rows=page.locator('//table[@name="BookTable"]/tbody/tr')
    # web_Table_Rows_Name=page.locator('//table[@name="BookTable"]/tbody/tr[x]/td[2]')
    # page.wait_for_timeout(2000)
    # Total_rows=web_Table_Rows.count()
    # print(f"total rows in web table is {Total_rows}")
    # for x in range(2,Total_rows+1):
        # text=page.locator(f'//table[@name="BookTable"]/tbody/tr[{x}]/td[2]').inner_text()
    #     print(text)
    #--For
    Rows=page.locator('//table[@class="-striped -highlight table table-striped table-bordered table-hover"]/tbody/tr')
    Total_Rows=Rows.count()
    #Find out which row has Name Kierra
    for x in range(1,Total_Rows+1):
        text=page.locator(f'//table[@class="-striped -highlight table table-striped table-bordered table-hover"]/tbody/tr[{x}]/td[1]').inner_text().strip()
        if (text=="Cierra"):
            print(f'Row number {x} has First Name as "Cierra"')
        else:
            print(f'Row {x} donot have First Name "Cierra"')    
    #get all colmns name
    Col=page.locator('//table[@class="-striped -highlight table table-striped table-bordered table-hover"]/thead/tr/th')
    Col=Col.count()
    print(Col)
    for x in range(1,Col+1):
        text=page.locator(f'//table[@class="-striped -highlight table table-striped table-bordered table-hover"]/thead/tr/th[{x}]').inner_text().strip()
        print(text,end=",")
    else:    
        print("")
    
    SearchBox=page.locator('//input[@id="searchBox"]')
    SearchBox.fill("Kierra")
    page.wait_for_timeout(2000)
    print(Rows.count())




        