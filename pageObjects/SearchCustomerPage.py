from selenium.webdriver.common.by import By


class SearchCustomer:
    customer_menu="//a[@href='#']//p[contains(text(),'Customers')]"
    customer_sub_menu="//a[@class='nav-link active']//i[@class='nav-icon far fa-dot-circle']"
    txt_email="//input[@type='email']"
    txt_first_name="//input[@id='SearchFirstName']"
    txt_last_name="//input[@id='SearchLastName']"
    btn_search="//button[@id='search-customers']"

    search_whole_table="//table[@role='grid']"
    table_xpath="//table[@id=customers-grid']"
    table_rows="//table[@id='customers-grid']//tbody/tr"
    table_cols="//table[@id='customers-grid']//tbody/tr/td"

    def type(self,locator,value):
        self.driver.find_element(By.XPATH,locator).send_keys(value)


    def __init__(self,driver):
        self.driver=driver

    def click_customers_menu(self):
        self.driver.find_element(By.XPATH,self.customer_menu).click()

    def click_customer_sub_menu(self):
        self.driver.find_element(By.XPATH,self.customer_sub_menu).click()

    def set_email(self,email):
        self.type(self.txt_email,email)

    def set_first_name(self,first_name):
        self.type(self.txt_first_name,first_name)


    def set_last_name(self,last_name):
        self.type(self.txt_last_name,last_name)

    def click_search(self):
        self.driver.find_element(By.XPATH,self.btn_search).click()

    def no_of_rows(self):
        return len(self.driver.find_elements(By.XPATH,self.table_rows))

    def no_of_cols(self):
        return len(self.driver.find_elements(By.XPATH,self.table_cols))

    def search_customer_by_email(self,email):
        flag=False
        for r in range(1,self.no_of_rows()+1):
            table=self.driver.find_element(By.XPATH,self.table_xpath)
            email=table.find_element(By.XPATH,"//table[@id='customers-grid']//tbody/tr["+str(r)+"]/td[2]").text
            if email==email:
                flag=True
                break
        return flag

    def search_customer_by_name(self,name):
        flag=False
        for r in range(1,self.no_of_rows()+1):
            table=self.driver.find_element(By.XPATH,self.table_xpath)
            name=table.find_element(By.XPATH,"//table[@id='customers-grid']//tbody/tr["+str(r)+"]/td[3]").text
            if name==name:
                flag=True
                break
        return flag




