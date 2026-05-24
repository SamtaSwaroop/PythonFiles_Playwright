from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    browser = p.chromium.launch(headless=False)
    context = browser.new_context(viewport={"width": 1920, "height": 1080})
    page=context.new_page()
    page.goto("https://uncodemy.com/")
    page.wait_for_timeout(2000)
    Category=page.locator('//span[@id="categoriesBtn"]')

    FullStackDev=page.locator('//a[text()="Full-Stack-Development"]')
    FullStackWithNodeJs=page.locator('//a[text()="Full Stack With NodeJs"]')
    PythonFullStack=page.locator('//a[text()="Python Full Stack"]')
    fullstackreacttraining=page.locator('//a[@href="/course/java-full-stack-using-react-training-course-in-noida"]') # 
    WebDesigning=page.locator('//a[text()="Web Designing"]')#
    WebDevlopment=page.locator('//a[text()="Web Development"]')#
    Frontend=page.locator('//a[text()="Frontend"]')
    Angular=page.locator('//a[text()="Angular"]')
    ReactJs=page.locator('//a[text()="ReactJs"]')
    datastructurealgorithm=page.locator('//a[@href="/course/data-structure-and-algorithm-training-course-in-noida"]')
    Mean=page.locator('//a[text()="Mean"]')
    Mern=page.locator('//a[text()="Mern"]')

    fs_List_FullStackDev=[FullStackWithNodeJs,PythonFullStack,WebDesigning,WebDevlopment,WebDevlopment,Frontend,Angular,ReactJs,datastructurealgorithm,Mean,Mern]
    for i in fs_List_FullStackDev:
        Category.hover()
        page.wait_for_timeout(2000)
        FullStackDev.hover()
        page.wait_for_timeout(2000)
        i.click()
        page.wait_for_timeout(2000)
        page.go_back() #navigate to previous page

    #//a[text()="Data Science"]
    #---------------------------------
    # //a[text()="Python"]
    # //a[@href="/course/business-analyst-training-course-in-noida"]
    # //a[@href="/course/data-analytics-using-python-training-course-in-noida"]
    # //a[@href="/course/data-science-machine-learning-using-python-training-course-in-noida"]
    # //a[@href="/course/machine-learning-using-python-training-course-in-noida"]
    # //a[text()="AI Using Python"]
    DataScience=page.locator('//a[text()="Data Science"]')
    PythonCat=page.locator('//a[text()="Python"]')
    dataanalytics=page.locator('(//a[@href="/course/data-analytics-using-python-training-course-in-noida"])[1]')
    datasciencemachinelearning=page.locator('(//a[@href="/course/data-science-machine-learning-using-python-training-course-in-noida"])[1]')
    machinelearningpython=page.locator('//a[@href="/course/machine-learning-using-python-training-course-in-noida"][1]')
    AIUsingPython=page.locator('//a[text()="AI Using Python"]')
    List_DataScience=[PythonCat,dataanalytics,datasciencemachinelearning,AIUsingPython]    

    for i in List_DataScience:
        Category.hover()
        page.wait_for_timeout(2000)
        DataScience.hover()
        page.wait_for_timeout(2000)
        i.click()
        page.wait_for_timeout(2000)
        page.go_back()

#//a[text()="Software Testing"]
    # ---------------------------------------------------------------
    # //a[@href="/course/software-testing-training-course-in-noida"]
    # //a[@href="/course/manual-testing-course-in-noida"]
    # //a[@href="/course/automation-testing-course-in-noida"]
    # //a[@href="/course/istqb-training-course-in-noida"]
    # //a[@href="/course/manual-testing-course-in-noida"]
    # '--------------------------------------------------------'
    softwareTesting=page.locator('(//a[text()="Software Testing"])[1]')   
    softwareTestingSub=page.locator('(//a[@href="/course/software-testing-training-course-in-noida"])[1]')
    ManualTesting=page.locator('(//a[@href="/course/manual-testing-course-in-noida"])[1]')
    AutomationTesting=page.locator('//a[text()="Automation Testing"]')
    IstqbTraining=page.locator('//a[text()="ISTQB Training"]')
    Manualandsel=page.locator('//a[text()="Manual + Selenium"]')
    List_SoftwareTesting=[softwareTestingSub,ManualTesting,AutomationTesting,IstqbTraining,Manualandsel]
    for i in List_SoftwareTesting:
        Category.hover()
        page.wait_for_timeout(2000)
        softwareTesting.hover()
        page.wait_for_timeout(2000)
        i.click()
        page.wait_for_timeout(2000)
        page.go_back()

#//a[text()="Cloud Tools"]
    CloudTools=page.locator('//a[text()="Cloud Tools"]')
    MicrosoftAzure=page.locator('(//a[@href="/course/microsoft-azure-training-course-in-noida"])[1]')
    Devops=page.locator('(//a[@href="/course/devops-training-course-in-noida"])[1]')
    AmznWebServices=page.locator('(//a[@href="/course/aws-training-course-in-noida"])[1]')
    CloudComputing=page.locator('(//a[@href="/course/cloud-computing-training-course-in-noida"])[1]')
    SalesForce=page.locator('(//a[@href="/course/salesforce-training-course-in-noida"])[1]')
    Lis_CloudTools=[MicrosoftAzure,Devops,AmznWebServices,CloudComputing,SalesForce]
    for i in Lis_CloudTools:
        Category.hover()
        page.wait_for_timeout(2000)
        CloudTools.hover()
        page.wait_for_timeout(2000)
        i.click()
        page.wait_for_timeout(2000)
        page.go_back()


#//a[text()="Digital Marketing"]
    DigitalMarketing=page.locator('(//a[text()="Digital Marketing"])[1]')
    DigitalMarketingSub=page.locator('(//a[@href="/course/digital-marketing-training-course-in-noida"])[1]')
    AdvanceDigMarketing=page.locator('(//a[@href="/course/advance-digital-marketing-training-course-in-noida"])[1]')
    # seotraining=page.locator('//a[@href="/course/seo-training-course-in-noida"]') #ask Rishi
    seotraining=page.get_by_role("link",name="SEO(SearchEngine Optimization)")
    Li_DigitalMarketing=[seotraining,DigitalMarketingSub,AdvanceDigMarketing]
    for i in Li_DigitalMarketing:
        Category.hover()
        page.wait_for_timeout(2000)
        DigitalMarketing.hover()
        page.wait_for_timeout(1000)
        i.click()
        page.wait_for_timeout(2000)
        page.go_back()

#//a[text()="Java Technology+"]
    JavaTech=page.locator('//a[text()="Java Technology+"]')
    Javasub=page.locator('(//a[@href="/course/java-training-course-in-noida"])[1]')
    JavaForBeigers=page.locator('(//a[@href="/course/java-for-beginners-training-course-in-noida"])[1]')
    javaforexpert=page.locator('(//a[@href="/course/java-expert-training-course-in-noida"])[1]')
    javaforspringboot=page.locator('(//a[@href="/course/spring-boot-microservices-security-with-hibernate-training-course-in-noida"])[1]')
    LI_JavaTech=[Javasub,JavaForBeigers,javaforexpert,javaforspringboot]
    for i in LI_JavaTech:        
        Category.hover()
        page.wait_for_timeout(2000)
        JavaTech.hover()
        page.wait_for_timeout(2000)
        i.click()    
        page.wait_for_timeout(2000)
        page.go_back()


#//a[text()="Network & Security"]
    NetworkSecurity=page.locator('//a[text()="Network & Security"]')
    ethicalHacking=page.locator('(//a[@href="/course/ethical-hacking-course-in-noida"])[1]')
    cybersecurity=page.locator('(//a[@href="/course/cyber-security-training-course-in-noida"])[1]')
    ccnp=page.locator('(//a[@href="/course/ccnp-training-course-in-noida"])[1]')
    msca=page.locator('(//a[@href="/course/mcsa-training-course-in-noida"])[1]')
    vmware=page.locator('(//a[@href="/course/vmware-training-course-in-noida"])[1]')
    LI_NetworkSecurity=[ethicalHacking,cybersecurity,ccnp,msca]
    for i in LI_NetworkSecurity:
        Category.hover()
        page.wait_for_timeout(2000)
        NetworkSecurity.hover()
        page.wait_for_timeout(2000)
        i.click()
        page.wait_for_timeout(2000)
        page.go_back()
        page.wait_for_timeout(1000)
    
#//a[text()="Programming Language"]
    progLanguage=page.locator('//a[text()="Programming Language"]')
    CwithDataStructure=page.locator('(//a[@href="/course/c-with-data-structure-and-algorithm-training-course-in-noida"])[1]')
    cppTraining=page.locator('(//a[@href="/course/cpptraining-training-course-in-noida"])[1]')
    DotNet4monthstrainig=page.locator('(//a[@href="/course/net-4-months-training-course-in-noida"])[1]')
    Dotnetfullstack=page.locator('(//a[@href="/course/dotnet-full-stack-training-course-in-noida"])[1]')
    Rprogramming=page.locator('(//a[@href="/course/r-programming-training-course-in-noida"])[1]')
    Li_ProgLanguage=[CwithDataStructure,cppTraining,DotNet4monthstrainig,Dotnetfullstack,Rprogramming]
    for i in Li_ProgLanguage:
        Category.hover()        
        page.wait_for_timeout(1000)
        progLanguage.hover()  
        page.wait_for_timeout(1000)    
        i.click()
        page.wait_for_timeout(2000)
        page.go_back()
#//a[text()="CAD Training"]
    CADTraining=page.locator('//a[text()="CAD Training"]')
    AutoCadTraining=page.locator('(//a[@href="/course/autocad-training-course-in-noida"])[1]')
    cncProgramming=page.locator('(//a[@href="/course/cnc-programming-training-course-in-noida"])[1]')
    Li_CADTraining=[AutoCadTraining,cncProgramming]
    for i in Li_CADTraining:
        Category.hover()
        page.wait_for_timeout(1000)
        CADTraining.hover() 
        page.wait_for_timeout(1000)
        i.click() 
        page.wait_for_timeout(2000)
        page.go_back()
#//a[text()="Graphic Designing"]     
    GraphicDesigning=page.locator('(//a[text()="Graphic Designing"])[1]')
    GraphicDesigningSub=page.locator('(//a[@href="/course/graphic-designing-training-course-in-noida"])[1]')
    UIUXtraining=page.locator('(//a[text()="UI/UX Designing"])[1]')
    LI_GraphicsDesigning=[GraphicDesigningSub,UIUXtraining]
    for i in LI_GraphicsDesigning:        
        Category.hover()
        page.wait_for_timeout(2000)
        GraphicDesigning.hover()  
        page.wait_for_timeout(1000)   
        i.click()
        page.wait_for_timeout(2000)
        page.go_back()
