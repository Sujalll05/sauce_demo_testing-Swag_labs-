class ConformOD:
    def __init__(self, driver):
        self.driver = driver

    #for adding the product in bag
    def add_to_cart(self):
        self.driver.find_element('id', "add-to-cart-sauce-labs-backpack").click()
    #for checking the same product which we are added is present or not
    def cart(self):
        self.driver.find_element("xpath", '//a[@class="shopping_cart_link"]').click()

    def checkout(self):
        self.driver.find_element('id', "checkout").click()

    #add information

    def fname_text_field(self, fname):
        self.driver.find_element('id', "first-name").send_keys(fname)

    def lname_text_field(self, lname):
        self.driver.find_element('id', "last-name").send_keys(lname)

    def zip_code_text_field(self, zip_code):
        self.driver.find_element('id', "postal-code").send_keys(zip_code)

    def continue_btn(self):
        self.driver.find_element('id', "continue").click()