from pages.Base_Page import BasePage


class LoginPage(BasePage):
    def __init__(self, page):
        super().__init__(page)

        #locators
        self.user_name = page.get_by_role("textbox", name="Email")
        self.password = page.get_by_role("textbox", name="Password")
        self.SignIn_button =page.get_by_role("button", name="Sign in")
        self.Email_error_text = "*Incorrect email!"

    def enter_username(self,username):
        self.fill_on_textbox(self.user_name,username)

    def enter_password(self,password):
        self.fill_on_textbox(self.password,password)

    def click_SignIn(self):
        self.click_on_element(self.SignIn_button)













