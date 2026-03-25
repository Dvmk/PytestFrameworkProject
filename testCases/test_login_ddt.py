import time

import pytest

from pageObjects.LoginPage import Loginpage
from utilities.readProperties import ReadConfig
from utilities.customeLogger import LogGen
from utilities import XLUtils

class Test002Login:
    baseUrl=ReadConfig.getapplicationurl()
    path="./TestData/LoginData.xlsx"
    logger=LogGen.loggen()

    @pytest.mark.regression
    def test_login_ddt(self,setup):
        self.logger.info("********* Test002login **********")
        self.logger.info("********* Verify Login Test *********")

        self.driver=setup
        self.driver.get(self.baseUrl)
        self.lp=Loginpage(self.driver)
        self.rows=XLUtils.getrowcount(self.path,"Sheet1")
        print("number of rows",self.rows)

        lst_status=[]

        for r in range(2,self.rows+1):
            self.user=XLUtils.readData(self.path,"Sheet1",r,1)
            self.password=XLUtils.readData(self.path,"Sheet1",r,2)
            self.exp=XLUtils.readData(self.path,"Sheet1",r,3)

            self.lp.setusername(self.user)
            self.lp.setpassword(self.password)
            self.lp.clicklogin()

            time.sleep(5)


            act_title=self.driver.title
            exp_title="Dashboard / nopCommerce administration"

            if act_title==exp_title:
                if self.exp=="Pass":
                    self.logger.info("*********Passed*******")
                    self.lp.clicklogout()
                    lst_status.append("Pass")
                elif self.exp=="Fail":
                    self.logger.info("*********Failed*******")
                    self.lp.clicklogout()
                    lst_status.append("Fail")
            elif act_title!=exp_title:
                if self.exp=="Pass":
                    self.logger.info("*******Failed **********")
                    lst_status.append("Fail")
                elif self.exp=="Fail":
                    self.logger.info("********Pass*******")
                    lst_status.append("Pass")
            if "Fail" not in lst_status:
                self.logger.info("********* Login DDT is passed **********")
                self.driver.close()
                assert True
            else:
                self.logger.info("********* Login DDT is failed *********")
                self.driver.close()
                assert False

            self.logger.info("********* End of the login DDT test **********")
            self.logger.info("********** completed Test002login **********")