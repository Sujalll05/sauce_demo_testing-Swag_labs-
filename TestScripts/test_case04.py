from time import sleep
from POM.locked_user import Locked_user
import pytest


@pytest.mark.order(4)

def test_locked_user(setup):
    lc_user = Locked_user(setup)

    lc_user.un_text_field("locked_out_user")
    lc_user.pwd_text_field("secret_sauce")
    lc_user.login_btn()
sleep(10)

