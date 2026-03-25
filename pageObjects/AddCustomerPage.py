from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait, Select
from selenium.webdriver.support import expected_conditions as EC


class AddCustomer:

    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 20)

    # Locators
    # lnkCustomer_menu = (By.XPATH, "//a[@href='#']//p[contains(text(),'Customers')]")
    customer_menu= (By.XPATH, "//p[contains(text(),'Customers')]")
    customer_sub = (By.XPATH, "//a[@href='/Admin/Customer/List']")
    btnAddNew = (By.XPATH, "//a[@class='btn btn-primary']")            #"//a[class='btn btn-primary']")

    txtEmail = (By.ID, "SearchEmail")
    txtPassword = (By.ID, "Password")
    txtFName = (By.ID, "FirstName")
    txtLName = (By.ID, "LastName")

    rbMale = (By.ID, "Gender_Male")
    rbFemale = (By.ID, "Gender_Female")

    txtCompanyName = (By.ID, "Company")

    cbTaxExempt = (By.ID, "IsTaxExempt")

    txtCustomerRole = (By.XPATH, "//input[@role='searchbox']")
    lstitemRegistered = (By.XPATH, "//li[text()='Registered']")
    lstitemGuests = (By.XPATH, "//li[text()='Guests']")

    drpVendor = (By.ID, "VendorId")

    cbActive = (By.ID, "Active")
    cbChangePassword = (By.ID, "MustChangePassword")

    txtAdminComment = (By.ID, "AdminComment")

    btnSave = (By.XPATH, "//button[@name='save']")

    # Reusable Wait Methods
    def click(self, locator):
        self.wait.until(EC.element_to_be_clickable(locator)).click()

    def type(self, locator, value):
        try:
            element = self.wait.until(EC.visibility_of_element_located(locator))
            element.clear()
            element.send_keys(value)

        except Exception as e:
            print(f"Failed for locator: {locator}")
            raise e

    def wait_for_page_load(self):
        self.wait.until(
            lambda driver: driver.execute_script("return document.readyState") == "complete"
        )

    # Actions
    def click_on_customers_menu(self):
        self.click(self.customer_menu)

    def click_on_customer_sub_menu(self):
        self.click(self.customer_sub)

    def click_on_add_new(self):
        self.click(self.btnAddNew)


    def enter_email_id(self, email):
        self.type(self.txtEmail, email)

    def enter_password(self, password):
        self.type(self.txtPassword, password)

    def enter_fname_id(self, firstname):
        self.type(self.txtFName, firstname)

    def enter_lname_id(self, lastname):
        self.type(self.txtLName, lastname)

    def set_gender(self, gender):
        if gender == "Male":
            self.click(self.rbMale)
        else:
            self.click(self.rbFemale)

    def enter_company_name(self, companyname):
        self.type(self.txtCompanyName, companyname)

    def set_tax(self):
        self.click(self.cbTaxExempt)

    def customer_role(self, role):
        self.click(self.txtCustomerRole)
        self.type(self.txtCustomerRole, role)

        if role == "Registered":
            self.click(self.lstitemRegistered)
        elif role == "Guests":
            self.click(self.lstitemGuests)

    def set_vendor(self, value):
        element = self.wait.until(EC.visibility_of_element_located(self.drpVendor))
        Select(element).select_by_visible_text(value)

    def set_active(self):
        self.click(self.cbActive)

    def change_password(self):
        self.click(self.cbChangePassword)

    def write_admin_comment(self, comment):
        self.type(self.txtAdminComment, comment)

    def save_details(self):
        self.click(self.btnSave)












