import pytest

from pageObjects.SearchCustomerPage import SearchCustomer
from pageObjects.LoginPage import Loginpage
from utilities.readProperties import ReadConfig
from utilities.customeLogger import LogGen

class Test004searchCustomer:
    baseUrl=ReadConfig.getapplicationurl()
    username=ReadConfig.getusername()
    password=ReadConfig.getpassword()
    logger=LogGen.loggen()

    @pytest.mark.regression
    def test_search_customer_email(self,setup):
        self.logger.info("************ Test0004searchCustomer ************")
        self.driver=setup
        self.driver.get(self.baseUrl)
        self.driver.maximize_window()

        self.lp=Loginpage(self.driver)
        self.lp.setusername(self.username)
        self.lp.setpassword(self.password)
        self.lp.clicklogin()
        self.logger.info("********* Login success **********")

        self.logger.info("********* Starting Search Customer **********")

        self.searchcustomer = SearchCustomer(self.driver)
        self.searchcustomer.customer_menu
        self.searchcustomer.customer_sub_menu

        self.logger.info("******** search customer by email id ***********")
        searchcust=SearchCustomer(self.driver)
        searchcust.set_email("james_pan@nopCommerce.com")
        searchcust.click_search()

        status=searchcust.search_customer_by_email("james_pan@nopCommerce.com")
        assert True==status
        self.logger.info("********* Test004SearchCustomer passed ************ ***********")

