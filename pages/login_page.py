class LoginPage:
    def __init__(self, driver):
        self.driver = driver
        self.url = "https://www.saucedemo.com/"
        self.user="#user-name"
        self.pwd="#password"
        self.btn="#login-button"

    def open(self):
        self.driver.get(self.url)

    def login(self, user, pwd):
        self.driver.find_element("css selector", self.user).send_keys(user)
        self.driver.find_element("css selector", self.pwd).send_keys(pwd)
        self.driver.find_element("css selector", self.btn).click()
