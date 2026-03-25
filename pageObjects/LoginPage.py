
from selenium.webdriver.common.by import By


class Loginpage:
    textbox_username_id="Email"
    textbox_password_id="Password"
    button_login_xpath= "//button[@type=\"submit\"]"
    link_logout_linktext="Logout"




    def __init__(self,driver):
        self.driver=driver


    def setusername(self,useremail):
        email=(self.driver.find_element(By.ID,self.textbox_username_id))
        email.clear()
        email.send_keys(useremail)


    def setpassword(self,password):
        self.driver.find_element(By.ID,self.textbox_password_id).clear()
        self.driver.find_element(By.ID,self.textbox_password_id).send_keys(password)


    def clicklogin(self):
        self.driver.find_element(By.XPATH,self.button_login_xpath).click()

    def clicklogout(self):
        self.driver.find_element(By.XPATH,self.link_logout_linktext).click()
