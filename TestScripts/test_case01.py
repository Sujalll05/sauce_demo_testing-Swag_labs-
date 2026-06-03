from time import sleep
from POM.login import Loginpage
import pytest

@pytest.mark.order(1)
def test_login_std(setup):
    driver = setup
    login = Loginpage(driver)

    login.un_text_field("standard_user")
    login.pwd_text_field("secret_sauce")
    login.login_btn()
sleep(10)