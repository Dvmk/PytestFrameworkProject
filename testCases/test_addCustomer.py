import random
import string

import pytest

from pageObjects.LoginPage import Loginpage
from pageObjects.AddCustomerPage import AddCustomer
from utilities.customeLogger import LogGen
from utilities.readProperties import ReadConfig


def random_generator(size=8,chars=string.ascii_lowercase + string.digits):
    return ''.join(random.choice(chars) for _ in range(size))



class Test003TestAddCustomer:
    baseUrl=ReadConfig.getapplicationurl()
    username=ReadConfig.getusername()
    password=ReadConfig.getpassword()
    logger=LogGen.loggen()


    @pytest.mark.sanity
    def test_addcustomer(self,setup):
        self.logger.info("********* Test003TestAddCustomer *********")
        self.driver=setup
        self.driver.get(self.baseUrl)
        self.driver.maximize_window()

        self.lp=Loginpage(self.driver)
        self.lp.setusername(self.username)
        self.lp.setpassword(self.password)
        self.lp.clicklogin()
        self.logger.info("********** login successfully*********")

        self.logger.info("********* Starting Add Customer Test *********")

        self.addcust=AddCustomer(self.driver)
        self.addcust.click_on_customers_menu()

        self.addcust.click_on_customer_sub_menu()
        self.addcust.click_on_add_new()

        self.logger.info("******** Providing customer details ***********")

        self.email= random_generator() + "@gmail.com"
        self.addcust.enter_email_id()
        self.addcust.enter_password("test123")
        self.addcust.enter_fname_id("Dulam")
        self.addcust.enter_lname_id("swamy")
        self.addcust.set_gender("Male")
        self.addcust.enter_company_name("Infosys")
        self.addcust.set_tax()
        self.addcust.customer_role("Guests")
        self.addcust.set_vendor("Vendor 2")
        self.addcust.set_active()
        self.addcust.change_password()
        self.addcust.write_admin_comment("this is add customer details ")
        self.addcust.save_details()

        self.logger.info("********* Saving customer info ***********")

        self.logger.info("********* Add customer validation started **********")

        self.msg=self.driver.find_element_by_tag_name("body").text
        print(self.msg)

        if 'customer has been added successfully.' in self.msg:
            assert True==True
            self.logger.info("******** Add customer test passed ***********")
        else:
            self.driver.save_screenshot("./Screenshots"+"test_addCustomer.png")
            self.logger.error("********* Add customer test failed *****************")
            assert True==False

        self.driver.close()
        self.logger.info("********** Test003TestAddCustomer passed **********")






