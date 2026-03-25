import pytest

from pageObjects.LoginPage import Loginpage
from utilities.readProperties import ReadConfig
from utilities.customeLogger import LogGen

class Test001Login:
    baseUrl=ReadConfig.getapplicationurl()
    username=ReadConfig.getusername()
    password=ReadConfig.getpassword()

    logger=LogGen.loggen()
    @pytest.mark.regression
    def test_homepagetitle(self,setup):

        self.logger.info("*********** Test001Login ***********")
        self.logger.info("*********** Verifying Home Page Title ********** ")
        self.driver=setup
        self.driver.get(self.baseUrl)
        act_title=self.driver.title
        if act_title=="nopCommerce demo store. Login":
            assert True
            self.driver.close()
            self.logger.info("*********** Home page title is passed**********")

        else:
            self.driver.save_screenshot("./Screenshots/test_homepagetitle.png")
            self.driver.close()
            self.logger.error("********** Home page title is failed **********")
            assert False

    @pytest.mark.sanity
    @pytest.mark.regression
    def test_login(self,setup):

        self.logger.info("************* Verifying the login test ********")
        self.driver = setup
        self.driver.get(self.baseUrl)
        self.lp=Loginpage(self.driver)
        self.lp.setusername(self.username)
        self.lp.setpassword(self.password)
        self.lp.clicklogin()
        actual_title=self.driver.title
        if actual_title=="Dashboard / nopCommerce administration":
            assert True
            self.driver.close()
            self.logger.info("***********  login test case is passed **********")
        else:
            self.driver.save_screenshot("./Screenshots/test_login.png")
            self.driver.close()
            self.logger.error("********** login test case is failed ***********")
            assert False




