from pages.Base_Page import BasePage


class Dashboard(BasePage):
    def __init__(self, page):
        super().__init__(page)
        self.dropdown_button = page.locator("#profile-click-icon")
        self.logout = page.get_by_text("Log out")
    def click_logout(self):
        self.click_on_element(self.dropdown_button)
        self.click_on_element(self.logout)
