from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    browser = p.chromium.launch(headless=False)
    page = browser.new_page()
    page.goto("https://www.tranktechnologies.com/")
    page.wait_for_timeout(3000)

    Vertical=page.locator('(//a[text()="Verticals"])[1]')
    # # 1.
    # Trading=page.locator('//strong[text()="Trading"]')
    # Stock_Trading=page.locator('(//a[text()="Stock Trading"])[1]')
    # Paper_Trading=page.locator('(//a[text()="Paper Trading"])[1]')
    # CFD_Trading=page.locator('(//a[text()="CFD Trading"])[1]')
    # Algo_Trading=page.locator('(//a[text()="Algo Trading"])[1]')
    # Web_Portal_Trading=page.locator('(//a[text()="Web Portal Trading"])[1]')
    # Custom_Trading=page.locator('(//a[@href="https://www.tranktechnologies.com/custom-trading-software-development-company"])[1]')
    # Trading_Appdev_Maschussets=page.locator('(//a[@href="https://www.tranktechnologies.com/stock-trading-development-in-massachusetts"])[1]')

    # Stock_TradingPage=page.locator('//li[text()="Stock Trading"]')
    # Paper_Trading_page=page.locator('//li[text()="Paper Trading"]')
    # CFD_Trading_Page=page.locator('//li[text()="CFD Trading"]')
    # Algo_Trading_Page=page.locator('//li[text()="Algo Trading"]')
    # WebPortal_Trading_Page=page.locator('//li[text()="Trading Web Portal"]')
    # Trading_Maschusetss_page=page.locator('//li[text()="Trading in Massachusetts"]')
    # Custom_Trading_Page=page.locator('//li[text()="Custom Trading"]')

    # Li_Trading=[Stock_Trading,Paper_Trading,CFD_Trading,Algo_Trading,Web_Portal_Trading,Custom_Trading,Trading_Appdev_Maschussets]

    # for x in Li_Trading:
    #     Vertical.hover()
    #     page.wait_for_timeout(1000)
    #     Trading.hover()
    #     page.wait_for_timeout(1000)
    #     x.click()
    #     page.wait_for_timeout(3000)
    #     if (Stock_TradingPage.is_visible()):
    #         print("Navigated to Stock trading successfully")
    #         page.go_back()
    #     elif (Paper_Trading_page.is_visible()):  
    #         print("Navigated to Paper trading successfully")
    #         page.go_back() 
    #     elif (CFD_Trading_Page.is_visible()):  
    #         print("Navigated to CFD Trading page  successfully")
    #         page.go_back()  
    #     elif (Algo_Trading_Page.is_visible()):  
    #         print("Navigated to Algo Trading page  successfully")
    #         page.go_back()
    #     elif (WebPortal_Trading_Page.is_visible()):  
    #         print("Navigated to Web Portal Trading page  successfully")
    #         page.go_back() 
    #     elif (Trading_Maschusetss_page.is_visible()):  
    #         print("Navigated to stock-trading-development-in-massachusetts page   successfully")
    #         page.go_back()  
    #     elif (Custom_Trading_Page.is_visible()):  
    #         print("Navigated to Custom Trading page   successfully")
    #         page.go_back()                                                                         
    #     else:
    #         print("Failed to land to Correct Page") 
        

    # #2.Retail and ecommerce
    # RetailEcommrc=page.locator('//strong[text()="Retail and Ecommerce"]')
    # eCommercewedev=page.locator('(//a[@href="https://www.tranktechnologies.com/ecommerce-web-development-company"])[2]')
    # eCommerceAppdev=page.locator('(//a[@href="https://www.tranktechnologies.com/ecommerce-app-development"])[1]')

    # eCommerceAppDev_Page=page.locator('(//a[text()="eCommerce App Development"])[2]')
    # pageisnotworking=page.locator('//span[text()="This page isn’t working right now"]')


    # Li_RetailNeCommerce=[eCommercewedev,eCommerceAppdev]   
    # for x in Li_RetailNeCommerce:
    #     Vertical.hover()
    #     page.wait_for_timeout(1000)
    #     RetailEcommrc.hover()
    #     page.wait_for_timeout(2000)
    #     x.click()
    #     page.wait_for_timeout(3000) 
    #     if (eCommerceAppDev_Page.is_visible()):
    #         print("Sucessfully landed to eCommerce App Development Page")
    #         page.go_back()
    #     elif (pageisnotworking.is_visible()):
    #         print("Page is not working")
    #         page.go_back()    
    #     else:
    #         print("Failed to land to Correct Page") 
    #         page.go_back()   
               

    # # 3.HealthCare
    # HealtCare=page.locator('//strong[text()="Healthcare"]')
    # DietNdNutrition=page.locator('(//a[@href="https://www.tranktechnologies.com/diet-and-nutrition-app-developement"])[1]')
    # healthTrackingApp=page.locator('(//a[text()="Health tracking App"])[1]')

    # DietAnNutrition_Page=page.locator('//li[text()="Diet & Nutritions"]')
    # Li_HeathCare=[DietNdNutrition,healthTrackingApp]
    # HealthTracking_page=page.locator('//li[text()="Health Tracking App"]')
    # for x in Li_HeathCare:
    #     Vertical.hover()
    #     page.wait_for_timeout(1000)
    #     HealtCare.hover()
    #     page.wait_for_timeout(2000)
    #     x.click()
    #     page.wait_for_timeout(3000)
    #     if  (DietAnNutrition_Page.is_visible()):
    #         print("Sucessfully Landed to Diet and Nutrition Page")
    #         page.go_back() 
    #     elif(HealthTracking_page.is_visible()):
    #         print("Sucessfully Landed to Health Tracking app  Page")
    #         page.go_back() 
    #     else:
    #         print("Failed to land to Correct Page")   
    #         page.go_back()                

             
    
    # #   4.Fintect
    # FinTech=page.locator('//strong[text()="Fintech"]')
    # PosSoftwareDev=page.locator('(//a[@href="https://www.tranktechnologies.com/pos-software-development-company"])[1]')
    # Crypto=page.locator('(//a[text()="Crypto"])[1]')

    # PosSoftwareLand_Page=page.locator('//li[text()="POS Software Development"]')
    # Crypto_landPage=page.locator('//li[text()="Crypto"]')


    # Li_Fintech=[PosSoftwareDev,Crypto] 
    # for x in Li_Fintech:
    #     Vertical.hover()
    #     page.wait_for_timeout(1000)
    #     FinTech.hover()
    #     page.wait_for_timeout(2000)
    #     x.click()
    #     page.wait_for_timeout(3000)
    #     if  (PosSoftwareLand_Page.is_visible()):
    #         print("Sucessfully Landed to [POS Software Development] Page")
    #         page.go_back() 
    #     elif(Crypto_landPage.is_visible()):
    #         print("Sucessfully Landed to [Crypto]  Page")
    #         page.go_back() 
    #     else:
    #         print("Failed to land to Correct Page")   
    #         page.go_back()         

          

    # # 5. custom app
    # CustomApp=page.locator('//strong[text()="Custom App"]')
    # DesktopAppdev=page.locator('(//a[@href="https://www.tranktechnologies.com/desktop-application-development-company"])[1]')
    # HRMDev=page.locator('(//a[text()="HRM Development"])[1]')
    # Travel=page.locator('(//a[text()="Travel"])[1]')
    # DatingAppdev=page.locator('(//a[text()="Dating App Development"])[1]')
    # CRMDevUSA=page.locator('(//a[text()="CRM Development USA"])[1]')
    # CRMDev=page.locator('(//a[text()="CRM Development"])[1]')
    # ERPAppdev=page.locator('(//a[text()="ERP App Development"])[1]')
    # ELearning=page.locator('(//a[text()="E-Learning"])[1]')
    # RealEstate=page.locator('(//a[text()="Real Estate"])[1]')

    # Li_CustomApp=[DesktopAppdev,HRMDev,Travel,DatingAppdev,CRMDevUSA,CRMDev,ERPAppdev,ELearning,RealEstate]
    # #pages
    # DesktopApp_Devlopment_Page=page.locator('(//a[text()="Desktop App Development"])[1]')
    # HRMdevelopment_Page=page.locator('(//a[text()="HRM Development"])[3]')
    # TravelAppDev_Page=page.locator('//li[text()="Travel App Development"]')
    # DatingApp_Page=page.locator('//li[text()="Dating App"]')
    # CRMDevUSA_Page=page.locator('//h2[text()="Customer Relationship Management (CRM) Software Development "]')
    # CRMDev_Page=page.locator('(//a[text()="CRM Development"])[3]')
    # ERPDev_Page=page.locator('//li[text()="ERP App Development"]')
    # ELearning_Page=page.locator('//li[text()="E-Learning"]')
    # RealEstate_Page=page.locator('//li[text()="Real Estate"]')


    # for x in Li_CustomApp:
    #     Vertical.hover()
    #     page.wait_for_timeout(1000)
    #     CustomApp.hover()
    #     page.wait_for_timeout(1000)
    #     x.click()
    #     page.wait_for_timeout(2000)
    #     if DesktopApp_Devlopment_Page.is_visible(): 
    #         print(f'Sucessfully landed to [{DesktopApp_Devlopment_Page.inner_text()}] Page.')
    #         page.go_back()
    #     elif HRMdevelopment_Page.is_visible():
    #         print(f'Sucessfully landed to [{HRMdevelopment_Page.inner_text()}] Page.')
    #         page.go_back()
    #     elif TravelAppDev_Page.is_visible():
    #         print(f'Sucessfully landed to [{TravelAppDev_Page.inner_text()}] Page.')
    #         page.go_back()
    #     elif DatingApp_Page.is_visible():
    #         print(f"Sucessfully landed to [{DatingApp_Page.inner_text()}] Page.")
    #         page.go_back() 
    #     elif CRMDevUSA_Page.is_visible():
    #         print(f"Sucessfully landed to [{CRMDevUSA_Page.inner_text()}] Page.")
    #         page.go_back()
    #     elif CRMDev_Page.is_visible():
    #         print(f"Sucessfully landed to [{CRMDev_Page.inner_text()}] Page.")
    #         page.go_back()
    #     elif ERPDev_Page.is_visible():
    #         print(f"Sucessfully landed to [{ERPDev_Page.inner_text()}] Page.")
    #         page.go_back()  
    #     elif ELearning_Page.is_visible():
    #         print(f"Sucessfully landed to [{ELearning_Page.inner_text()}] Page.")
    #         page.go_back()
    #     elif RealEstate_Page.is_visible():
    #         print(f"Sucessfully landed to [{RealEstate_Page.inner_text()}] Page.")
    #         page.go_back()                                    
             
    
    # ##############################################
    # TEchnologies Page
    Technologies=page.locator('(//a[text()="Technologies"])[1]')
    EcommerceDev=page.locator('//strong[text()="eCommerce Development"]')
    MagentoDev=page.locator('//a[text()="Magento Development"]')
    CodeginiterDev=page.locator('(//a[text()="Codeigniter Development"])[1]')
    BigCommerce=page.locator('(//a[text()="Big Commerce"])[1]')
    CSCartDev=page.locator('(//a[text()="CS-Cart Development"])[1]')
    NopCommerce=page.locator('(//a[@href="https://www.tranktechnologies.com/nopcommerce-design-and-development-company"])[1]')
    LaravelDev=page.locator('(//a[text()="Laravel Development"])[1]')
    DrupalDev=page.locator('(//a[text()="Drupal Development"])[1]')
    JoomladEv=page.locator('(//a[text()="Joomla Development"])[1]')
    OpenCartDev=page.locator('(//a[text()="Opencart Development"])[1]')
    WordPressDev=page.locator('(//a[text()="WordPress Development"])[1]')
    ShopifyDev=page.locator('(//a[text()="Shopify Development"])[1]')
    NodeJsDev=page.locator('(//a[text()="Node JS Development"])[1]')
    WooCommerce=page.locator('(//a[text()="Woo Commerce"])[1]')
    prestashopDev=page.locator('(//a[text()="Prestashop Development"])[1]')
    WixDev=page.locator('(//a[text()="Wix Development"])[1]')
    ReactJsDev=page.locator('(//a[text()="React JS Development"])[1]')

    Li_Ecommercedev=[MagentoDev,CodeginiterDev,BigCommerce,CSCartDev,NopCommerce,LaravelDev,DrupalDev,JoomladEv,OpenCartDev,WordPressDev,ShopifyDev,NodeJsDev,WooCommerce,prestashopDev,WixDev,ReactJsDev]

    Magnetodev_page=page.locator('(//li[text()="Magento Development"])[1]')
    CodeigniterDev_Page=page.locator('(//li[text()="Codeigniter Development"])[1]')
    BigCommerceDev_Page=page.locator('//li[text()="Big Commerce Development"]')
    CSCartDev_Page=page.locator('//li[text()="CS-Cart Development"]')
    NopCommerceDev_Page=page.locator('//li[text()="Nop Commerce Development"]')
    LarvelDev_Page=page.locator('(//li[text()="Laravel Development"])[1]')
    DrupalDev_page=page.locator('(//li[text()="Drupal Development"])[1]')
    Joomladev_page=page.locator('(//li[text()="Joomla Development"])[1]')
    OpencartDev_Page=page.locator('(//li[text()="OpenCart Development"])[1]')
    Wordpressdev_Page=page.locator('(//li[text()="Wordpress Development"])[1]')
    Shopifydev_Page=page.locator('(//li[text()="Shopify Development"])[1]')
    NodeJsdev_page=page.locator('(//li[text()="Node JS Development"])[1]')
    WooCommerceDev_Page=page.locator('//li[text()="Woo Commerce Development"]')
    pretashopdev_page=page.locator('(//li[text()="Prestashop Development"])[1]')
    WixDev_Page=page.locator('(//li[text()="Wix Development"])[1]')
    ReactJsdev_page=page.locator('(//li[text()="React JS Development"])[1]')

    for x in Li_Ecommercedev:
        Technologies.hover()
        page.wait_for_timeout(1000)
        EcommerceDev.hover()
        page.wait_for_timeout(1000)
        x.click()
        page.wait_for_timeout(1000) 
        if Magnetodev_page.is_visible(): 
            print(f'Sucessfully landed to [{Magnetodev_page.inner_text()}] Page.')
            page.go_back()
        elif CodeigniterDev_Page.is_visible():
            print(f'Sucessfully landed to [{CodeigniterDev_Page.inner_text()}] Page.')
            page.go_back()
        elif BigCommerceDev_Page.is_visible():
            print(f'Sucessfully landed to [{BigCommerceDev_Page.inner_text()}] Page.')
            page.go_back()
        elif CSCartDev_Page.is_visible():
            print(f"Sucessfully landed to [{CSCartDev_Page.inner_text()}] Page.")
            page.go_back() 
        elif NopCommerceDev_Page.is_visible():
            print(f"Sucessfully landed to [{NopCommerceDev_Page.inner_text()}] Page.")
            page.go_back()
        elif LarvelDev_Page.is_visible():
            print(f"Sucessfully landed to [{LarvelDev_Page.inner_text()}] Page.")
            page.go_back()
        elif DrupalDev_page.is_visible():
            print(f"Sucessfully landed to [{DrupalDev_page.inner_text()}] Page.")
            page.go_back()  
        elif Joomladev_page.is_visible():
            print(f"Sucessfully landed to [{Joomladev_page.inner_text()}] Page.")
            page.go_back()
        elif OpencartDev_Page.is_visible():
            print(f"Sucessfully landed to [{OpencartDev_Page.inner_text()}] Page.")
            page.go_back()  
        elif Wordpressdev_Page.is_visible():
            print(f"Sucessfully landed to [{Wordpressdev_Page.inner_text()}] Page.")
            page.go_back()
        elif NodeJsdev_page.is_visible():
            print(f"Sucessfully landed to [{NodeJsdev_page.inner_text()}] Page.")
            page.go_back()  
        elif WooCommerceDev_Page.is_visible():
            print(f"Sucessfully landed to [{WooCommerceDev_Page.inner_text()}] Page.")
            page.go_back()
        elif pretashopdev_page.is_visible():
            print(f"Sucessfully landed to [{pretashopdev_page.inner_text()}] Page.")
            page.go_back()                   
        elif ReactJsdev_page.is_visible():
            print(f"Sucessfully landed to [{ReactJsdev_page.inner_text()}] Page.")
            page.go_back()  
        elif WixDev_Page.is_visible():
            print(f"Sucessfully landed to [{WixDev_Page.inner_text()}] Page.")
            page.go_back()
        else:
            print("Landed to incorrect page")
            page.go_back()    


    #Mobile App Dev
    MobileAppDev=page.locator('//strong[text()="Mobile App Development"]')
    ReactNativeMobileAppDev=page.locator('(//a[@href="https://www.tranktechnologies.com/react-native-mobile-app-development"])[1]')
    XamarianMobileAppdev=page.locator('(//a[@href="https://www.tranktechnologies.com/xamarin-mobile-app-development"])[1]')
    FlutterAppDev=page.locator('(//a[@href="https://www.tranktechnologies.com/flutter-mobile-app-development"])[1]')
    SwiftAppdev=page.locator('(//a[@href="https://www.tranktechnologies.com/swift-mobile-app-development"])[1]')
    EnterpriseMobileAppdev=page.locator('(//a[@href="https://www.tranktechnologies.com/enterprise-mobile-app-development"])[1]')
    KotlinAppdev=page.locator('(//a[@href="https://www.tranktechnologies.com/kotlin-mobile-app-development"])[1]')
    IonicMobileAppDev=page.locator('(//a[@href="https://www.tranktechnologies.com/ionic-mobile-app-development"])[1]')
    AppointmentBookingDev=page.locator('href="https://www.tranktechnologies.com/appointment-booking-development"')
    Li_MobileAppDev=[ReactNativeMobileAppDev,XamarianMobileAppdev,FlutterAppDev,SwiftAppdev,EnterpriseMobileAppdev,KotlinAppdev,IonicMobileAppDev,AppointmentBookingDev]

    ReactNativeDev_Page=page.locator('//li[text()="React Native Development"]')
    Xarmindev_Page=page.locator('//li[text()="Xarmin Development"]')
    FlutterDev_Page=page.locator('//li[text()="Flutter Development"]')
    SwiftDevlopment_Page=page.locator('//li[text()="Swift Development"]')
    EnterpriseDev_Page=page.locator('(//li[text()="Enterprise Development"])[1]')
    Kotlindev_Page=page.locator('(//li[text()="Kotlin Development"])[1]')
    Iconicdev_Page=page.locator('//li[text()="Iconic Development"]')
    AppointmentDev_page=page.locator('//li[text()="Appointment Development"]')

    for x in Li_MobileAppDev:
        Technologies.hover()
        page.wait_for_timeout(1000)
        MobileAppDev.hover()
        page.wait_for_timeout(2000)
        x.click()
        if ReactNativeDev_Page.is_visible(): 
            print(f'Sucessfully landed to [{ReactNativeDev_Page.inner_text()}] Page.')
            page.go_back()
        elif Xarmindev_Page.is_visible():
            print(f'Sucessfully landed to [{Xarmindev_Page.inner_text()}] Page.')
            page.go_back()
        elif FlutterDev_Page.is_visible():
            print(f'Sucessfully landed to [{FlutterDev_Page.inner_text()}] Page.')
            page.go_back()
        elif SwiftDevlopment_Page.is_visible():
            print(f"Sucessfully landed to [{SwiftDevlopment_Page.inner_text()}] Page.")
            page.go_back() 
        elif EnterpriseDev_Page.is_visible():
            print(f"Sucessfully landed to [{EnterpriseDev_Page.inner_text()}] Page.")
            page.go_back()
        elif Kotlindev_Page.is_visible():
            print(f"Sucessfully landed to [{Kotlindev_Page.inner_text()}] Page.")
            page.go_back()
        elif AppointmentDev_page.is_visible():
            print(f"Sucessfully landed to [{AppointmentDev_page.inner_text()}] Page.")
            page.go_back()  
        elif Joomladev_page.is_visible():
            print(f"Sucessfully landed to [{Joomladev_page.inner_text()}] Page.")
            page.go_back()
        elif OpencartDev_Page.is_visible():
            print(f"Sucessfully landed to [{OpencartDev_Page.inner_text()}] Page.")
            page.go_back()  
        elif Wordpressdev_Page.is_visible():
            print(f"Sucessfully landed to [{Wordpressdev_Page.inner_text()}] Page.")
            page.go_back()
        elif NodeJsdev_page.is_visible():
            print(f"Sucessfully landed to [{NodeJsdev_page.inner_text()}] Page.")
            page.go_back()  
        elif WooCommerceDev_Page.is_visible():
            print(f"Sucessfully landed to [{WooCommerceDev_Page.inner_text()}] Page.")
            page.go_back()
        page.wait_for_timeout(3000) 
        page.go_back()      

    # #Artifical Intelligence
    # ArtificialIntelligence=page.locator('(//a[@href="https://www.tranktechnologies.com/artificial-intelligence-development-services-company-india"])[1]')
    # Technologies.hover()
    # page.wait_for_timeout(2000)
    # ArtificialIntelligence.click()
    # page.wait_for_timeout(2000)
    # page.go_back() 
    # page.wait_for_timeout(2000)

    #BLOG
    blog=page.locator('(//a[@href="https://www.tranktechnologies.com/blog/"])[1]')
    blog_AppDev=page.locator('//a[@href="/blog/category/app-development/"]')
    blog_WebDevlopment=page.locator('//a[@href="/blog/category/web-development/"]')
    bog_SoftwareDevelopment=page.locator('//a[@href="/blog/category/software-development/"]')
    blog_DigitalMarketing=page.locator('//a[@href="/blog/category/digital-marketing/"]')
    blog_EmailMarketing=page.locator('//a[@href="/blog/category/email-marketing/"]')
    blog_ArtificalIntelligence=page.locator('//a[@href="/blog/category/artificial-intelligence/"]')
    blog_UIUXdesign=page.locator('//a[@href="/blog/category/ui-ux-design/"]')