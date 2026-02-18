class BasePage:
    def __init__(self,page):
        self.page = page

    def wait_for_element(self,locator):
        locator.wait_for(state="visible")

    def click_on_element(self,locator):
        self.wait_for_element(locator)
        locator.click()

    def fill_on_textbox(self,locator,text):
        self.wait_for_element(locator)
        locator.fill(text)



