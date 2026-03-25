import pytest
from selenium import webdriver
from pytest_metadata.plugin import metadata_key


@pytest.fixture
def setup(browser):
    if browser=="chrome":
        driver=webdriver.Chrome()
        driver.implicitly_wait(10)
        print("launching chrome")
    elif browser=="firefox":
        driver=webdriver.Firefox()
        print("launching firefox")
    else:
        driver=webdriver.Ie()
    return driver

def pytest_addoption(parser): #this will get the value from CLI/hooks
    parser.addoption("--browser")

@pytest.fixture()
def browser(request):  #this will return the browser value to setup method
    return request.config.getoption("--browser")

######## pytest HTML reports #########

## It is hook for adding environment info to html report####
def pytest_configure(config):
    config.stash[metadata_key]['Project Name']='nop Commerce'
    config.stash[metadata_key]['Module Name']='Customers'
    config.stash[metadata_key]['Tester Name']='Swamy'

# it is hook for delete/modify environment info to html report
@pytest.hookimpl(optionalhook=True)
def pytest_metadata(metadata):
    metadata.pop("JAVA_HOME",None)
    metadata.pop("Plugins",None)

