from time import sleep
import sys
import os

sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from POM.login import Loginpage
from POM.cart_checkout import ConformOD
import pytest


@pytest.mark.login(2)
def test_cart_checkout(setup):

    driver = setup

    # Login
    login = Loginpage(driver)
    login.un_text_field("standard_user")
    login.pwd_text_field("secret_sauce")
    login.login_btn()

    #oderselecting to conformation
    check = ConformOD(driver)
    check.add_to_cart()
    check.cart()
    check.checkout()

    check.fname_text_field("Sujal")
    check.lname_text_field("Virdande")
    check.zip_code_text_field("204080")
    check.continue_btn()

sleep(10)
