from time import sleep
import sys
import os

sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from POM.problame_user import Problame_user
from POM.cart_checkout import ConformOD
import pytest

@pytest.mark.oder(3)

def test_login_locked(setup):
    driver = setup

    p_user = Problame_user(driver)
    p_user.un_text_field("problem_user")
    p_user.pwd_text_field("secret_sauce")
    p_user.login_btn()

    check = ConformOD(driver)
    check.add_to_cart()
    check.cart()
    check.checkout()

    check.fname_text_field("Sujal")
    check.lname_text_field("Virdande")
    check.zip_code_text_field("204080")
    check.continue_btn()

sleep(10)




