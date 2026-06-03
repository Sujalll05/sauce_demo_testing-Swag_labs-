from selenium import webdriver
from time import sleep
import pytest
@pytest.fixture

def setup():
    opt = webdriver.ChromeOptions()
    opt.add_experimental_option("detach", True)
    driver = webdriver.Chrome(options=opt)
    driver.get("https://www.saucedemo.com/")
    driver.maximize_window()
    yield driver
    sleep(3)
    driver.quit()
