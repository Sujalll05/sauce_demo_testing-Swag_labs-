
class Problame_user:
    def __init__(self, driver):
        self.driver = driver

    def un_text_field(self, un):
        self.driver.find_element('id', "user-name").send_keys(un)

    def pwd_text_field(self, pwd):
        self.driver.find_element('id', "password").send_keys(pwd)

    def login_btn(self):
        self.driver.find_element('id', "login-button").click()